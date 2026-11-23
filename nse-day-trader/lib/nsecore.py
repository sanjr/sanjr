"""nsecore: the shared core of the NSE Day Trader skills.

Standard-library Python only (3.8+). Everything here is about the National
Stock Exchange of India, cash segment (NSE_EQ):

  * time      India Standard Time (UTC+5:30, no daylight saving)
  * calendar  NSE trading days, holidays and special sessions (Upstox's public
              holiday API, cached, with a bundled fallback list)
  * session   9:15 AM to 3:15 PM continuous trading. Since Monday 2026-08-03
              NSE runs a closing auction after 3:15 PM: the bars from 3:15 to
              3:29 carry no trades and one closing print. Before that date the
              continuous session ran to 3:30 PM. Every tool here works on the
              continuous part only, so old and new sessions line up.
  * universe  NSE equity symbols from Upstox's public instrument file, plus
              the Nifty index lists from NSE's archive
  * candles   Upstox's public historical-candle API (no login, no key)
  * charges   Indian intraday / delivery costs: brokerage, STT, exchange
              charges, SEBI fee, stamp duty, GST
  * files     everything lands in ./trader/ (or $NSE_TRADER_DIR)

Not financial advice. Free data can lag or be wrong: check anything that
matters against your broker.
"""

import concurrent.futures
import datetime
import gzip
import json
import math
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.0.0"
UA = "nse-day-trader/%s (personal research tool; python-urllib)" % VERSION

IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
OPEN = datetime.time(9, 15)
CONT_END_NEW = datetime.time(15, 15)      # closing auction era
CONT_END_OLD = datetime.time(15, 30)
CLOSING_AUCTION_FROM = datetime.date(2026, 8, 3)
BAR_MIN = 5
SESSION_BARS = 72                         # 9:15 to 15:15 in 5-minute bars

UPSTOX = "https://api.upstox.com"
INSTRUMENTS_URL = "https://assets.upstox.com/market-quote/instruments/exchange/NSE.json.gz"
NSE_ARCHIVE = "https://nsearchives.nseindia.com"
INDEX_LISTS = {
    "nifty50": "/content/indices/ind_nifty50list.csv",
    "nifty100": "/content/indices/ind_nifty100list.csv",
    "nifty200": "/content/indices/ind_nifty200list.csv",
    "nifty500": "/content/indices/ind_nifty500list.csv",
    "midcap150": "/content/indices/ind_niftymidcap150list.csv",
    "smallcap250": "/content/indices/ind_niftysmallcap250list.csv",
    "bank": "/content/indices/ind_niftybanklist.csv",
}
INDEX_KEYS = {"NIFTY": "NSE_INDEX|Nifty 50", "BANKNIFTY": "NSE_INDEX|Nifty Bank"}

HERE = os.path.dirname(os.path.abspath(__file__))


class NSEError(Exception):
    """A problem the user can act on. Tools print it and exit 2."""


# ------------------------------------------------------------------ files

def trader_dir():
    d = os.environ.get("NSE_TRADER_DIR") or os.path.join(os.getcwd(), "trader")
    os.makedirs(d, exist_ok=True)
    return d


def cache_dir():
    d = os.path.join(trader_dir(), "cache")
    os.makedirs(d, exist_ok=True)
    return d


def tpath(name):
    return os.path.join(trader_dir(), name)


def read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except ValueError as e:
        raise NSEError("%s is not valid JSON: %s" % (path, e))


def write_json(path, doc):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=2, ensure_ascii=False, default=str)
        f.write("\n")
    os.replace(tmp, path)
    return path


DEFAULT_CONFIG = {
    "capital": 100000,              # rupees in the trading account
    "max_loss_per_trade": 500,      # rupees lost at the stop, charges included
    "daily_loss_limit": 1500,       # stop trading for the day after this
    "max_trades_per_day": 3,
    "max_open_positions": 2,
    "min_reward_risk": 1.5,         # target vs stop, after charges
    "max_position_pct": 50,         # one position's value as % of capital
    "leverage": 1,                  # 1 = no margin. MIS margin only if you raise it (max 5)
    "product": "MIS",               # MIS (intraday) or CNC (delivery)
    "entry_window": ["09:30", "14:30"],
    "flat_by": "15:05",             # out by then, win or lose
    "min_price": 50,
    "min_turnover_cr": 10,          # 20-day average daily turnover, in crore
    "paper": True,
    "broker": "paper",              # paper | zerodha | upstox | dhan | angelone
    "brokerage": {"per_order": 20, "pct": 0.03},   # min(Rs 20, 0.03%) per executed order
}


def load_config():
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    user = read_json(tpath("config.json"), {}) or {}
    if not isinstance(user, dict):
        raise NSEError("trader/config.json must be a JSON object")
    for k, v in user.items():
        if k.startswith("_"):
            continue
        if isinstance(v, dict) and isinstance(cfg.get(k), dict):
            cfg[k].update(v)
        else:
            cfg[k] = v
    if float(cfg["leverage"]) > 5:
        raise NSEError("leverage %s is above SEBI's 5x intraday cap; set 1 to 5" % cfg["leverage"])
    if str(cfg["product"]).upper() not in ("MIS", "CNC"):
        raise NSEError('product must be "MIS" or "CNC"')
    cfg["product"] = str(cfg["product"]).upper()
    return cfg


# ------------------------------------------------------------------ time

def now_ist():
    return datetime.datetime.now(IST).replace(tzinfo=None, microsecond=0)


def parse_now(text):
    """'2026-11-23 10:15' (IST), '10:15' (today IST) or ISO with an offset -> naive IST."""
    if not text:
        return now_ist()
    t = text.strip()
    m = re.match(r"^(\d{1,2}):(\d{2})$", t)
    if m:
        d = now_ist().date()
        return datetime.datetime.combine(d, datetime.time(int(m.group(1)), int(m.group(2))))
    t = t.replace("Z", "+00:00").replace("T", " ")
    try:
        dt = datetime.datetime.fromisoformat(t)
    except ValueError:
        raise NSEError('--now wants "YYYY-MM-DD HH:MM" in India time, got %r' % text)
    if dt.tzinfo is not None:
        dt = dt.astimezone(IST).replace(tzinfo=None)
    return dt


def parse_date(text):
    if not text:
        return None
    try:
        return datetime.date.fromisoformat(text.strip())
    except ValueError:
        raise NSEError("dates look like 2026-11-23, got %r" % text)


def parse_hhmm(text, what="time"):
    m = re.match(r"^\s*(\d{1,2}):(\d{2})\s*$", str(text or ""))
    if not m or int(m.group(1)) > 23 or int(m.group(2)) > 59:
        raise NSEError("%s wants a 24-hour India time like 10:15, got %r" % (what, text))
    return datetime.time(int(m.group(1)), int(m.group(2)))


def clock(t):
    """time/datetime -> '10:15 AM'."""
    h = t.hour % 12 or 12
    return "%d:%02d %s" % (h, t.minute, "AM" if t.hour < 12 else "PM")


def day_label(d):
    return "%s %s" % (d.strftime("%a"), d.isoformat())


def slot_time(i):
    """Bar index -> its start time. Bar 0 starts 9:15."""
    m = 9 * 60 + 15 + BAR_MIN * i
    return datetime.time(m // 60, m % 60)


def slot_of(t):
    """time -> bar index (start time 9:15 -> 0)."""
    return ((t.hour * 60 + t.minute) - (9 * 60 + 15)) // BAR_MIN


def bar_end(b):
    """When a bar is over: a Bar knows its own length; a bare datetime is taken as a 5-minute bar."""
    if isinstance(b, datetime.datetime):
        return b + datetime.timedelta(minutes=BAR_MIN)
    return b.t + datetime.timedelta(minutes=b.m)


# ------------------------------------------------------------------ network

_rate_lock = threading.Lock()
_last_call = [0.0]
MIN_GAP = 0.03        # seconds between calls across all threads (~30 a second)


def _throttle():
    with _rate_lock:
        wait = _last_call[0] + MIN_GAP - time.time()
        if wait > 0:
            time.sleep(wait)
        _last_call[0] = time.time()


def http_get(url, timeout=25, tries=4, binary=False, accept="*/*"):
    """GET with a polite pace and retries on 429 / 5xx / network errors.
    NSE_OFFLINE=1 in the environment makes every call fail fast (tests use it)."""
    if os.environ.get("NSE_OFFLINE"):
        raise NSEError("offline (NSE_OFFLINE is set): no network for " + urllib.parse.urlsplit(url).netloc)
    last = None
    for attempt in range(tries):
        _throttle()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept,
                                                   "Accept-Encoding": "identity"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            last = "HTTP %d from %s: %s" % (e.code, urllib.parse.urlsplit(url).netloc, body.strip())
            if e.code == 429 or e.code >= 500:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise NSEError(last)
        except (urllib.error.URLError, OSError) as e:
            last = "network error for %s: %s" % (urllib.parse.urlsplit(url).netloc, e)
            time.sleep(1.0 * (attempt + 1))
    raise NSEError(last or "no answer from " + url)


def cached_fetch(name, url, max_age_s, binary=False):
    """Fetch through a file cache in trader/cache. Falls back to a stale copy on failure."""
    path = os.path.join(cache_dir(), name)
    fresh = os.path.exists(path) and time.time() - os.path.getmtime(path) < max_age_s
    if not fresh:
        try:
            data = http_get(url, binary=binary)
            with open(path, "wb") as f:
                f.write(data if binary else data.encode("utf-8"))
            return data
        except NSEError:
            if not os.path.exists(path):
                raise
            sys.stderr.write("note: %s unreachable, using the cached copy from %s\n" % (
                urllib.parse.urlsplit(url).netloc,
                datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d %H:%M")))
    with open(path, "rb") as f:
        data = f.read()
    return data if binary else data.decode("utf-8")


# ------------------------------------------------------------------ calendar

_calendar = None


def _ms_to_ist(ms):
    return datetime.datetime.fromtimestamp(ms / 1000.0, IST).replace(tzinfo=None)


def parse_holidays(doc):
    """Upstox holiday JSON -> {date_iso: {"desc", "type", "nse": None | [open, close]}}."""
    out = {}
    for h in (doc or {}).get("data", []):
        d = h.get("date")
        if not d:
            continue
        closed = "NSE" in (h.get("closed_exchanges") or [])
        win = [o for o in (h.get("open_exchanges") or []) if o.get("exchange") == "NSE"]
        if not closed and not win:
            continue
        rec = {"desc": h.get("description", ""), "type": h.get("holiday_type", "")}
        if closed:
            rec["nse"] = None
        else:
            a, b = _ms_to_ist(win[0]["start_time"]), _ms_to_ist(win[0]["end_time"])
            rec["nse"] = [a.strftime("%H:%M"), b.strftime("%H:%M")]
        out[d] = rec
    return out


def calendar():
    """Holiday map for every year we have: live API (cached a day) merged over the bundled file."""
    global _calendar
    if _calendar is not None:
        return _calendar
    cal = {}
    bundled = read_json(os.path.join(HERE, "nse_holidays.json"), {}) or {}
    cal.update(bundled.get("days", {}))
    try:
        txt = cached_fetch("holidays.json", UPSTOX + "/v2/market/holidays", 86400)
        cal.update(parse_holidays(json.loads(txt)))
    except (NSEError, ValueError):
        pass
    _calendar = cal
    return cal


def calendar_years():
    return sorted({int(k[:4]) for k in calendar()})


def session(d):
    """(open, continuous_end, note) for date d, or None if NSE is closed.

    Weekends are closed unless the holiday list names a special session (a
    Budget Sunday, Muhurat trading). Special sessions return their own window."""
    rec = calendar().get(d.isoformat())
    if rec is not None:
        if rec.get("nse") is None:
            return None
        a, b = parse_hhmm(rec["nse"][0]), parse_hhmm(rec["nse"][1])
        normal = (a == OPEN and b == CONT_END_OLD)
        if normal and rec.get("type") != "SPECIAL_TIMING":
            pass       # a settlement holiday: a normal trading day
        else:
            end = min(b, cont_end_for(d)) if b >= CONT_END_NEW else b
            return a, end, "special session: %s %s-%s" % (rec.get("desc", ""), rec["nse"][0], rec["nse"][1])
    if d.weekday() >= 5:
        return None
    return OPEN, cont_end_for(d), ""


def cont_end_for(d):
    return CONT_END_NEW if d >= CLOSING_AUCTION_FROM else CONT_END_OLD


def closed_reason(d):
    rec = calendar().get(d.isoformat())
    if rec and rec.get("nse") is None:
        return "NSE holiday: " + rec.get("desc", "")
    if d.weekday() >= 5:
        return "weekend"
    return ""


def is_trading_day(d):
    return session(d) is not None


def calendar_known(d):
    return d.year in calendar_years()


def prev_trading_day(d):
    x = d - datetime.timedelta(days=1)
    for _ in range(15):
        if is_trading_day(x):
            return x
        x -= datetime.timedelta(days=1)
    return x


def next_trading_day(d):
    x = d + datetime.timedelta(days=1)
    for _ in range(15):
        if is_trading_day(x):
            return x
        x += datetime.timedelta(days=1)
    return x


def market_status(now):
    """('open'|'pre-open'|'closed', text)."""
    s = session(now.date())
    if s is None:
        nxt = next_trading_day(now.date())
        return "closed", "NSE is closed today (%s). Next session: %s" % (closed_reason(now.date()) or "special", day_label(nxt))
    o, e, note = s
    t = now.time()
    if t < datetime.time(9, 0) and o == OPEN:
        return "closed", "before the pre-open (9:00 AM). Continuous trading %s to %s" % (clock(o), clock(e))
    if t < o:
        return "pre-open", "pre-open auction; continuous trading starts %s" % clock(o)
    if t < e:
        return "open", "continuous trading until %s%s" % (clock(e), (" (" + note + ")") if note else "")
    return "closed", "continuous trading ended at %s today; next session %s" % (clock(e), day_label(next_trading_day(now.date())))


# ------------------------------------------------------------------ universe

_instruments = None


def instruments():
    """{SYMBOL: {"key", "isin", "name", "tick", "series"}} for NSE cash equities.

    From Upstox's public NSE instrument file (refreshed daily). Series EQ and BE
    (BE = trade-to-trade, delivery only) plus SM (SME) are kept; tick is in rupees."""
    global _instruments
    if _instruments is not None:
        return _instruments
    raw = cached_fetch("NSE.json.gz", INSTRUMENTS_URL, 20 * 3600, binary=True)
    rows = json.loads(gzip.decompress(raw).decode("utf-8"))
    out = {}
    for x in rows:
        if x.get("segment") != "NSE_EQ" or x.get("instrument_type") not in ("EQ", "BE", "SM", "ST", "BZ"):
            continue
        sym = x.get("trading_symbol")
        if not sym:
            continue
        rec = {"key": x["instrument_key"], "isin": x.get("isin", ""), "name": x.get("name", ""),
               "short": x.get("short_name") or x.get("name", ""),
               "tick": round(float(x.get("tick_size") or 5) / 100.0, 4),
               "series": x.get("instrument_type")}
        if sym in out and out[sym]["series"] == "EQ":
            continue
        out[sym] = rec
    if not out:
        raise NSEError("the Upstox instrument file had no NSE equities")
    _instruments = out
    return out


def lookup(symbol):
    s = normalize_symbol(symbol)
    if s in INDEX_KEYS:
        return {"key": INDEX_KEYS[s], "isin": "", "name": s, "short": s, "tick": 0.05, "series": "INDEX"}
    inst = instruments()
    if s not in inst:
        close = [k for k in inst if k.startswith(s[:4])][:6]
        raise NSEError("%s is not an NSE equity symbol%s" % (
            s, (" (did you mean %s?)" % ", ".join(close)) if close else ""))
    return inst[s]


def normalize_symbol(symbol):
    s = str(symbol or "").strip().upper()
    for suf in (".NS", "-EQ", ".NSE"):
        if s.endswith(suf):
            s = s[: -len(suf)]
    if s.startswith("NSE:"):
        s = s[4:]
    if not s:
        raise NSEError("empty symbol")
    return s


def index_list(name):
    """Symbols in an NSE index list (nifty50, nifty100, nifty200, nifty500, ...)."""
    name = name.lower()
    if name not in INDEX_LISTS:
        raise NSEError("unknown list %r; use one of %s, all, or SYM1,SYM2" % (name, ", ".join(INDEX_LISTS)))
    txt = cached_fetch("%s.csv" % name, NSE_ARCHIVE + INDEX_LISTS[name], 3 * 86400)
    lines = [l for l in txt.splitlines() if l.strip()]
    head = [h.strip().lower() for h in lines[0].split(",")]
    if "symbol" not in head:
        raise NSEError("NSE's %s list came back in an unexpected format" % name)
    i = head.index("symbol")
    return [l.split(",")[i].strip().upper() for l in lines[1:] if len(l.split(",")) > i]


_full_names = {}


def company_name(symbol):
    """The company's full name from NSE's list (Upstox's file truncates long names)."""
    sym = normalize_symbol(symbol)
    if not _full_names:
        try:
            equity_symbols()
        except NSEError:
            pass
    return _full_names.get(sym) or lookup(sym).get("short") or lookup(sym)["name"]


def equity_symbols():
    """NSE's own list of listed equities (EQUITY_L.csv): companies only, no ETFs.
    Falls back to a name test on the Upstox file if NSE's archive is unreachable."""
    try:
        txt = cached_fetch("EQUITY_L.csv", NSE_ARCHIVE + "/content/equities/EQUITY_L.csv", 86400)
        lines = txt.splitlines()
        if lines and lines[0].upper().startswith("SYMBOL"):
            syms = set()
            for l in lines[1:]:
                parts = l.split(",")
                if len(parts) >= 2 and parts[0].strip():
                    syms.add(parts[0].strip().upper())
                    _full_names[parts[0].strip().upper()] = parts[1].strip()
            return syms
    except NSEError:
        pass
    return {s for s, r in instruments().items()
            if " ETF" not in (" " + r["name"].upper()) and not s.endswith("BEES") and not s.endswith("ETF")}


_bands = None


def price_band(symbol):
    """The stock's daily price band in percent from NSE's sec_list.csv (2, 5, 10, 20),
    or None for 'No Band' (F&O stocks: dynamic bands, usually starting at 10%).
    Raises NSEError if the list cannot be read."""
    global _bands
    if _bands is None:
        txt = cached_fetch("sec_list.csv", NSE_ARCHIVE + "/content/equities/sec_list.csv", 12 * 3600)
        b = {}
        for line in txt.splitlines()[1:]:
            parts = line.split(",")
            if len(parts) >= 4:
                v = parts[3].strip()
                b[parts[0].strip().upper()] = float(v) if re.match(r"^\d+(\.\d+)?$", v) else None
        _bands = b
    return _bands.get(normalize_symbol(symbol), None)


def universe(spec):
    """'nifty200' | 'all' | 'RELIANCE,TCS' | a file of symbols -> [symbols] that exist on NSE.
    'all' = every EQ-series company on NSE (ETFs excluded); 'all+etf' keeps ETFs."""
    spec = (spec or "nifty200").strip()
    inst = instruments()
    if spec.lower() == "all":
        eq = equity_symbols()
        syms = sorted(s for s, r in inst.items() if r["series"] == "EQ" and s in eq)
    elif spec.lower() == "all+etf":
        syms = sorted(s for s, r in inst.items() if r["series"] == "EQ")
    elif spec.lower() in INDEX_LISTS:
        syms = index_list(spec)
    elif os.path.exists(spec):
        with open(spec, encoding="utf-8") as f:
            syms = [normalize_symbol(x) for x in re.split(r"[\s,]+", f.read()) if x.strip()]
    else:
        syms = [normalize_symbol(x) for x in spec.split(",") if x.strip()]
    return [s for s in dict.fromkeys(syms) if s in inst]


# ------------------------------------------------------------------ candles

class Bar(object):
    __slots__ = ("t", "o", "h", "l", "c", "v", "m")

    def __init__(self, t, o, h, l, c, v, m=BAR_MIN):
        self.t, self.o, self.h, self.l, self.c, self.v, self.m = t, o, h, l, c, v, m

    def as_list(self):
        return [self.t.strftime("%Y-%m-%d %H:%M"), self.o, self.h, self.l, self.c, self.v]

    def __repr__(self):
        return "Bar(%s o=%s h=%s l=%s c=%s v=%s)" % (self.t, self.o, self.h, self.l, self.c, self.v)


def parse_candles(doc, minutes=BAR_MIN):
    """Upstox candle JSON -> [Bar] oldest first (naive IST times). minutes = bar length."""
    if not isinstance(doc, dict) or doc.get("status") != "success":
        raise NSEError("Upstox answered: %s" % json.dumps(doc)[:200])
    out = []
    for c in doc.get("data", {}).get("candles", []) or []:
        t = datetime.datetime.strptime(c[0][:19], "%Y-%m-%dT%H:%M:%S")
        out.append(Bar(t, float(c[1]), float(c[2]), float(c[3]), float(c[4]), int(c[5] or 0), minutes))
    out.sort(key=lambda b: b.t)
    return out


def _q(key):
    return urllib.parse.quote(key, safe="")


def _candles(key, unit, n, to_d=None, from_d=None, intraday=False):
    if intraday:
        url = "%s/v3/historical-candle/intraday/%s/%s/%d" % (UPSTOX, _q(key), unit, n)
    else:
        url = "%s/v3/historical-candle/%s/%s/%d/%s/%s" % (UPSTOX, _q(key), unit, n, to_d.isoformat(), from_d.isoformat())
    return parse_candles(json.loads(http_get(url, accept="application/json")), n if unit == "minutes" else 1440)


def _month_chunks(start, end):
    """[start, end] split into ranges Upstox accepts for minute candles (< 1 month)."""
    out = []
    a = start
    while a <= end:
        b = min(end, a + datetime.timedelta(days=27))
        out.append((a, b))
        a = b + datetime.timedelta(days=1)
    return out


def _cache_name(key, unit, n, a, b):
    return "c_%s_%s%d_%s_%s.json" % (re.sub(r"[^A-Za-z0-9]", "_", key), unit[0], n, a.isoformat(), b.isoformat())


def history(symbol, start, end, minutes=BAR_MIN, today=None):
    """Minute bars (1..30) for symbol from start to end inclusive, oldest first.

    Past ranges are cached on disk (they never change); today's bars come from
    the intraday endpoint and are never cached."""
    info = lookup(symbol)
    today = today or now_ist().date()
    bars = []
    hist_end = min(end, today - datetime.timedelta(days=1))
    for a, b in _month_chunks(start, hist_end) if start <= hist_end else []:
        name = _cache_name(info["key"], "minutes", minutes, a, b)
        path = os.path.join(cache_dir(), name)
        doc = read_json(path) if b < today - datetime.timedelta(days=1) else None
        if doc is None:
            url = "%s/v3/historical-candle/%s/minutes/%d/%s/%s" % (UPSTOX, _q(info["key"]), minutes, b.isoformat(), a.isoformat())
            doc = json.loads(http_get(url, accept="application/json"))
            if b < today - datetime.timedelta(days=1) and doc.get("status") == "success":
                write_json(path, doc)
        bars.extend(parse_candles(doc, minutes))
    if end >= today:
        bars.extend(_candles(info["key"], "minutes", minutes, intraday=True))
    seen, out = set(), []
    for b in sorted(bars, key=lambda x: x.t):
        if b.t not in seen and start <= b.t.date() <= end:
            seen.add(b.t)
            out.append(b)
    return out


def daily(symbol, start, end, today=None):
    """Daily bars, oldest first. Today's (in-progress) bar is added when end >= today."""
    info = lookup(symbol)
    today = today or now_ist().date()
    bars = []
    hist_end = min(end, today - datetime.timedelta(days=1))
    if start <= hist_end:
        bars = _candles(info["key"], "days", 1, hist_end, start)
    if end >= today and is_trading_day(today) and now_ist().time() >= OPEN:
        try:
            bars.extend(_candles(info["key"], "days", 1, intraday=True))
        except NSEError:
            pass
    seen, out = set(), []
    for b in sorted(bars, key=lambda x: x.t):
        if b.t.date() not in seen:
            seen.add(b.t.date())
            out.append(b)
    return out


def continuous(bars, d=None):
    """Keep only continuous-session bars (drop pre-open stubs and the closing auction)."""
    out = []
    for b in bars:
        day = b.t.date()
        s = session(day)
        if s is None:
            if day.weekday() < 5 and not calendar_known(day):
                s = (OPEN, cont_end_for(day), "")
            else:
                continue
        o, e, _ = s
        start = b.t.time()
        if start < o:
            continue
        if bar_end(b) > datetime.datetime.combine(day, e):
            continue
        out.append(b)
    return out


def split_days(bars):
    """[Bar] -> {date: [Bar]} in order."""
    days = {}
    for b in bars:
        days.setdefault(b.t.date(), []).append(b)
    return days


def closed_bars(bars, now):
    """Bars that have finished by `now` (a bar is done when its 5 minutes are up)."""
    return [b for b in bars if bar_end(b) <= now]


def session_bars(symbol, d, now=None, minutes=BAR_MIN):
    """The continuous-session bars of date d, only those closed by `now`."""
    s = session(d)
    if s is None:
        raise NSEError("NSE was closed on %s (%s)" % (day_label(d), closed_reason(d) or "special"))
    bars = continuous(history(symbol, d, d, minutes=minutes))
    if now is not None:
        bars = closed_bars(bars, now)
    return bars


def last_price(symbol, now=None):
    """(price, time) from the latest closed 1-minute bar today, or the last close."""
    now = now or now_ist()
    d = now.date()
    if is_trading_day(d) and now.time() >= OPEN:
        bars = closed_bars(history(symbol, d, d, minutes=1), now)
        traded = [b for b in bars if b.v > 0] or bars
        if traded:
            return traded[-1].c, bar_end(traded[-1])
    # before the open, on a holiday, or no bars yet: the last official close
    db = daily(symbol, d - datetime.timedelta(days=15), d - datetime.timedelta(days=1))
    if not db:
        raise NSEError("no price for %s" % symbol)
    return db[-1].c, datetime.datetime.combine(db[-1].t.date(), CONT_END_OLD)


def fetch_many(func, items, workers=8, progress=None):
    """Run func(item) on many items in threads. Returns ({item: result}, {item: error})."""
    res, err = {}, {}
    done = [0]
    lock = threading.Lock()

    def run(it):
        try:
            r = func(it)
            with lock:
                res[it] = r
        except Exception as e:      # one bad symbol must not stop a scan of 2,000
            with lock:
                err[it] = str(e)
        with lock:
            done[0] += 1
            if progress and (done[0] % 100 == 0 or done[0] == len(items)):
                progress(done[0], len(items))

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        list(ex.map(run, items))
    return res, err


# ------------------------------------------------------------------ indicators

def sma(xs, n):
    return sum(xs[-n:]) / n if len(xs) >= n else None


def rsi(closes, n=14):
    """Wilder's RSI of the last value."""
    if len(closes) < n + 1:
        return None
    gains, losses = 0.0, 0.0
    for i in range(1, n + 1):
        d = closes[i] - closes[i - 1]
        gains += max(d, 0)
        losses += max(-d, 0)
    ag, al = gains / n, losses / n
    for i in range(n + 1, len(closes)):
        d = closes[i] - closes[i - 1]
        ag = (ag * (n - 1) + max(d, 0)) / n
        al = (al * (n - 1) + max(-d, 0)) / n
    if al == 0:
        return 100.0
    return 100 - 100 / (1 + ag / al)


def atr(bars, n=14):
    if len(bars) < 2:
        return None
    trs = []
    for i in range(1, len(bars)):
        b, p = bars[i], bars[i - 1].c
        trs.append(max(b.h - b.l, abs(b.h - p), abs(b.l - p)))
    use = trs[-n:]
    return sum(use) / len(use)


def opening_range(bars, minutes=15):
    """(high, low, k) of the bars inside the first `minutes` of the session; k = how many
    bars that is, so bars[k:] come after the range. A thin stock can miss bars (no
    trades in those 5 minutes): the range is built from the bars it has. None when no
    bar traded inside the range, or the range is not over yet."""
    if not bars:
        return None
    day = bars[0].t.date()
    s = session(day)
    start = datetime.datetime.combine(day, s[0] if s else OPEN)
    end = start + datetime.timedelta(minutes=minutes)
    first = [b for b in bars if start <= b.t < end]
    if not first:
        return None
    k = len(first)
    if bars[:k] != first:
        return None
    return max(b.h for b in first), min(b.l for b in first), k


# ------------------------------------------------------------------ prices and money

def round_tick(x, tick, mode="nearest"):
    """Round a price to the tick: 'down', 'up' or 'nearest'."""
    tick = tick or 0.05
    q = x / tick
    q = round(q, 6)
    if mode == "down":
        n = math.floor(q)
    elif mode == "up":
        n = math.ceil(q)
    else:
        n = math.floor(q + 0.5)
    return round(n * tick, 2)


def inr(x, dec=2):
    """12345678.5 -> 'Rs 1,23,45,678.50' (Indian grouping)."""
    neg = x < 0
    x = abs(x)
    whole = int(math.floor(round(x, dec)))
    frac = ("%.*f" % (dec, x - whole))[1:] if dec else ""
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts) + "," + tail
    return ("-" if neg else "") + "Rs " + s + frac


# Statutory rates (cash segment, NSE). Change them in trader/config.json under
# "charges" if they move. Sources: NSE circulars and SEBI fee notices as of 2026.
CHARGE_RATES = {
    "MIS": {"stt_sell": 0.00025, "stt_buy": 0.0, "stamp_buy": 0.00003},
    "CNC": {"stt_sell": 0.001, "stt_buy": 0.001, "stamp_buy": 0.00015},
    "exchange": 0.0000297,      # NSE transaction charge on turnover
    "sebi": 0.000001,           # Rs 10 a crore
    "ipft": 0.000001,           # NSE investor protection fund, Rs 10 a crore
    "gst": 0.18,                # on brokerage + exchange + SEBI fee
}


def charges(buy_value, sell_value, cfg=None, product=None):
    """Rupee charges for one round trip. Returns a dict with a 'total'."""
    cfg = cfg or DEFAULT_CONFIG
    product = (product or cfg.get("product", "MIS")).upper()
    rates = json.loads(json.dumps(CHARGE_RATES))
    for k, v in (cfg.get("charges") or {}).items():
        if isinstance(v, dict) and isinstance(rates.get(k), dict):
            rates[k].update(v)
        else:
            rates[k] = v
    br = cfg.get("brokerage") or {}
    per, pct = float(br.get("per_order", 20)), float(br.get("pct", 0.03)) / 100.0

    def brok(v):
        if v <= 0:
            return 0.0
        if product == "CNC" and br.get("cnc_free", True):
            return 0.0
        return min(per, v * pct)

    p = rates[product]
    out = {
        "brokerage": brok(buy_value) + brok(sell_value),
        "stt": buy_value * p["stt_buy"] + sell_value * p["stt_sell"],
        "exchange": (buy_value + sell_value) * rates["exchange"],
        "sebi": (buy_value + sell_value) * rates["sebi"],
        "ipft": (buy_value + sell_value) * rates["ipft"],
        "stamp": buy_value * p["stamp_buy"],
    }
    out["stt"] = round(out["stt"])        # STT is rounded to the rupee per contract note
    out["gst"] = (out["brokerage"] + out["exchange"] + out["sebi"] + out["ipft"]) * rates["gst"]
    out["total"] = round(sum(out.values()), 2)
    for k in list(out):
        out[k] = round(out[k], 2)
    return out


# ------------------------------------------------------------------ CLI helpers

def die(msg, code=2):
    sys.stderr.write("error: %s\n" % msg)
    sys.exit(code)


def main_guard(fn):
    """Run a tool's main(), turning NSEError into a clean message."""
    try:
        sys.exit(fn() or 0)
    except NSEError as e:
        die(str(e))
    except KeyboardInterrupt:
        sys.stderr.write("\nstopped\n")
        sys.exit(130)
    except BrokenPipeError:
        try:
            sys.stdout = open(os.devnull, "w")
        except OSError:
            pass
        sys.exit(0)


def disclaimer():
    return ("Not financial advice. Most intraday traders lose money (SEBI study, 2023: "
            "7 in 10 intraday traders in the cash segment lost money). Paper trade first.")
