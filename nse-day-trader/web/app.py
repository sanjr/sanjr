#!/usr/bin/env python3
"""NSE Day Trader dashboard: the same tools, in the browser, on your own computer.

  python3 web/app.py                 open http://127.0.0.1:8765
  python3 web/app.py --port 9000 --trader-dir ~/trading/trader

It listens on 127.0.0.1 only (this computer), uses the same trader/ folder as
the Claude skills (config.json, plan.json, orders.json, risk.json, paper/),
and never places a real order: the order button fills the PAPER account, and
only after you type yes for that exact order.
"""

import argparse
import calendar
import contextlib
import datetime
import importlib.util
import io
import json
import os
import sys
import threading
import traceback
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WEB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WEB)
sys.path.insert(0, os.path.join(ROOT, "lib"))
import nsecore as n  # noqa: E402
import deals  # noqa: E402


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


scan = _load("scan", "skills/nse-scanner/scan.py")
entry = _load("entry", "skills/nse-entry/entry.py")
exitp = _load("exitp", "skills/nse-exit/exit.py")
tm = _load("tm", "skills/nse-timemachine/timemachine.py")
size = _load("size", "skills/nse-budget/size.py")
risk = _load("risk", "skills/nse-risk/check.py")
ticket = _load("ticket", "skills/nse-broker/ticket.py")
news = _load("news", "skills/nse-news/news.py")

PAPER_LOCK = threading.Lock()
STATIC = {"/": ("index.html", "text/html; charset=utf-8"),
          "/vendor/lightweight-charts.js": ("vendor/lightweight-charts.standalone.production.js",
                                            "application/javascript; charset=utf-8")}


class A(object):
    def __init__(self, **kw):
        self.__dict__.update(kw)


def ts(dt):
    """Naive IST datetime -> epoch seconds as if UTC, so the chart's axis reads India time."""
    return calendar.timegm(dt.timetuple())


def when(q):
    """(date, now) from ?date=YYYY-MM-DD&at=HH:MM, or live now."""
    real = n.now_ist()
    d = n.parse_date(q.get("date")) or real.date()
    if q.get("at"):
        now = datetime.datetime.combine(d, n.parse_hhmm(q["at"], "at"))
    elif d == real.date():
        now = real
    else:
        s = n.session(d)
        now = datetime.datetime.combine(d, s[1] if s else n.CONT_END_NEW)
    if now > real:
        now = real
    return d, now


def bar_json(b):
    return {"time": ts(b.t), "open": b.o, "high": b.h, "low": b.l, "close": b.c, "volume": b.v}


# ------------------------------------------------------------------ API

def api_status(q):
    d, now = when(q)
    st, txt = n.market_status(now)
    cfg = n.load_config()
    led = ticket.load_ledger()
    closed = [p for p in led["positions"] if p["status"] == "closed" and p["date"] == d.isoformat()]
    return {"now": now.strftime("%Y-%m-%d %H:%M"), "real_now": n.now_ist().strftime("%Y-%m-%d %H:%M"),
            "market": st, "market_text": txt, "session": bool(n.session(d)),
            "closed_reason": n.closed_reason(d),
            "config": {k: cfg[k] for k in ("capital", "max_loss_per_trade", "daily_loss_limit", "max_trades_per_day",
                                           "min_reward_risk", "leverage", "product", "entry_window", "flat_by", "paper")},
            "today_pnl": round(sum(p.get("net_pnl", 0) for p in closed), 2),
            "open_positions": sum(1 for p in led["positions"] if p["status"] in ("open", "pending")),
            "trader_dir": n.trader_dir()}


def api_scan(q):
    d, now = when(q)
    cfg = n.load_config()
    kind = q.get("kind", "orb")
    common = dict(list=q.get("list", "nifty200"), now=now.strftime("%Y-%m-%d %H:%M"), date=d.isoformat(),
                  workers=16, verbose=False)
    if kind == "daily":
        doc = scan.cmd_daily(A(setup=None, **common), cfg)
    else:
        doc = scan.cmd_orb(A(at=now.strftime("%H:%M") if q.get("at") or d != n.now_ist().date() else None,
                             minutes=15, min_turnover=float(q.get("min_turnover", 1)), **common), cfg)
    n.write_json(n.tpath("scan.json"), doc)
    return doc


def api_analyze(q):
    """The whole chain for one stock at one moment: bars, entry, plan, time machine, size, risk."""
    sym = n.normalize_symbol(q.get("symbol", ""))
    info = n.lookup(sym)
    d, now = when(q)
    if n.session(d) is None:
        raise n.NSEError("NSE was closed on %s (%s)" % (n.day_label(d), n.closed_reason(d) or "special"))
    cfg = n.load_config()
    setup_txt = q.get("setup") or "orb"
    setup = entry.parse_setup(setup_txt)
    allbars = n.continuous(n.history(sym, d, d))
    closed = n.closed_bars(allbars, now)
    e = entry.evaluate(sym, closed, d, now, setup, 15, cfg)
    out = {"symbol": sym, "name": n.company_name(sym), "tick": info["tick"], "date": d.isoformat(),
           "now": now.strftime("%Y-%m-%d %H:%M"), "bars": [bar_json(b) for b in closed],
           "later_bars": [bar_json(b) for b in allbars if b not in closed] if q.get("reveal") == "1" else [],
           "entry": e}
    try:
        band = n.price_band(sym)
        out["band"] = band
    except n.NSEError:
        out["band"] = "?"
    if e.get("status") == "triggered":
        out["entry"]["trigger_ts"] = ts(datetime.datetime.combine(d, n.slot_time(e["trigger_bar"])))
    if e.get("status") != "triggered" and not q.get("entry"):
        return out
    # ---- the plan
    entry_px = float(q["entry"]) if q.get("entry") else e["entry"]
    entry_time = exitp._hhmm(e["trigger_time"]) if e.get("trigger_time") and not q.get("entry") else now.strftime("%H:%M")
    try:
        plan = exitp.build(A(symbol=sym, entry=entry_px, entry_time=entry_time, or_high=e.get("or_high"),
                             or_low=e.get("or_low"), stop=q.get("stop") or None, target=q.get("target") or "2R",
                             date=d.isoformat(), flat_by=None), cfg)
    except n.NSEError as x:
        out["plan_error"] = str(x)
        return out
    plan["setup"] = setup["kind"]
    plan["or_minutes"] = 15
    plan["entry_bar"] = e["trigger_bar"] if not q.get("entry") else max(0, n.slot_of(now.time()) - 1)
    n.write_json(n.tpath("entry.json"), e)
    n.write_json(n.tpath("plan.json"), plan)
    out["plan"] = plan
    # ---- time machine
    try:
        k = plan["entry_bar"]
        last = min(n.SESSION_BARS - 1, n.slot_of(n.parse_hhmm(plan["flat_by"])) - 1)
        hist = n.history(sym, d - datetime.timedelta(days=105), d - datetime.timedelta(days=1))
        sessions = tm.full_sessions(hist, d, 59)
        if len(sessions) < 20:
            raise n.NSEError("only %d complete past sessions (need 20): too thin to replay" % len(sessions))
        if not 0 <= k < last:
            raise n.NSEError("the entry is at or after the flat-by time")
        pool = tm.build_pool(sessions)
        mc = tm.simulate(pool, plan["entry"], plan["stop"], plan["target"], k, last, 10000, 19, 2)
        rec = None
        if setup["kind"] == "orb":
            sr = (plan["stop_rule"] or "or-mid").lower()
            rule = {"or_minutes": 15, "target_r": round((plan["target"] - plan["entry"]) / plan["risk_per_share"], 2)}
            if sr in ("or-mid", "or-low"):
                rule["stop"] = sr
            else:
                rule["stop"], rule["stop_pct"] = "pct", round(100 * plan["risk_per_share"] / plan["entry"], 3)
            wend = n.slot_of(n.parse_hhmm(cfg["entry_window"][1])) - 1
            rec = tm.history_replay(sessions, rule, last, info["tick"], wend)
        band_times = [ts(datetime.datetime.combine(d, n.slot_time(i))) for i in range(k, last + 1)]
        out["timemachine"] = {"mc": mc, "history": rec, "verdict": tm.verdict(mc), "band_times": band_times,
                              "sessions": [sessions[0][0].isoformat(), sessions[-1][0].isoformat(), len(sessions)]}
    except n.NSEError as x:
        out["timemachine_error"] = str(x)
    # ---- size + risk (writes orders.json and risk.json, like the CLI)
    try:
        doc = size.build(A(max_loss=None, capital=None, order_type="LIMIT"), cfg)
        n.write_json(n.tpath("orders.json"), doc)
        o = doc["orders"][0]
        out["order"] = o
        out["sizing"] = doc["sizing"]
        out["plain"] = ticket.plain(o)
        checks, px = risk.check_order(o, cfg, now, live=True)
        verdict = "BLOCK" if any(c["hard"] and not c["ok"] for c in checks) else "PASS"
        n.write_json(n.tpath("risk.json"), {"results": [{"id": o["id"], "symbol": sym, "verdict": verdict,
                                                          "checks": checks, "last_price": px,
                                                          "checked_at": now.isoformat(sep=" "), "paper": cfg["paper"]}],
                                             "made": n.now_ist().isoformat(sep=" ")})
        out["risk"] = {"verdict": verdict, "checks": checks, "last_price": px}
        ok, why = ticket.readiness(o, now)
        out["ready"] = {"ok": ok, "why": why}
    except n.NSEError as x:
        out["size_error"] = str(x)
    return out


def _capture(fn, *args):
    buf = io.StringIO()
    with PAPER_LOCK, contextlib.redirect_stdout(buf):
        fn(*args)
    return buf.getvalue().strip()


def api_paper(q, body):
    d, now = when(body)
    if str(body.get("confirm", "")).strip().lower() != "yes":
        raise n.NSEError('type "yes" to fill this order on paper')
    cfg = n.load_config()
    msg = _capture(ticket.cmd_paper, A(id=body.get("id", ""), yes=True), cfg, now)
    return {"message": msg, "ledger": ticket.load_ledger()}


def api_paper_update(q, body):
    d, now = when(body)
    msg = _capture(ticket.cmd_update, A(), n.load_config(), now)
    return {"message": msg, "ledger": ticket.load_ledger()}


def api_paper_close(q, body):
    d, now = when(body)
    if str(body.get("confirm", "")).strip().lower() != "yes":
        raise n.NSEError('type "yes" to close it')
    msg = _capture(ticket.cmd_close, A(id=body.get("id", ""), yes=True), n.load_config(), now)
    return {"message": msg, "ledger": ticket.load_ledger()}


def api_live(q):
    """Light, fast tick for the live page: the last 1-minute price and the 5-minute
    candle still forming, built from the 1-minute bars inside it."""
    sym = n.normalize_symbol(q.get("symbol", ""))
    n.lookup(sym)
    d, now = when(q)
    s = n.session(d)
    if s is None:
        return {"symbol": sym, "open": False}
    live = (d == n.now_ist().date() and not q.get("at"))
    ones = n.history(sym, d, d, minutes=1)
    # live: include the minute in progress (freshest price); replay: only finished minutes
    ones = [b for b in ones if (b.t <= now if live else n.bar_end(b) <= now)
            and datetime.datetime.combine(d, s[0]) <= b.t < datetime.datetime.combine(d, s[1])]
    traded = [b for b in ones if b.v > 0] or ones
    if not traded:
        return {"symbol": sym, "open": True, "price": None}
    last = traded[-1]
    slot = n.slot_of(last.t.time())
    start = datetime.datetime.combine(d, n.slot_time(slot))
    inside = [b for b in ones if start <= b.t < start + datetime.timedelta(minutes=n.BAR_MIN)]
    forming = None
    if inside:
        forming = {"time": ts(start), "open": inside[0].o, "high": max(b.h for b in inside),
                   "low": min(b.l for b in inside), "close": inside[-1].c, "volume": sum(b.v for b in inside),
                   "done": n.bar_end(start) <= now}
    return {"symbol": sym, "open": True, "price": last.c, "price_time": last.t.strftime("%H:%M"),
            "now": now.strftime("%H:%M:%S"), "forming": forming, "slot": slot, "live": live}


def api_ledger(q):
    led = ticket.load_ledger()
    closed = [p for p in led["positions"] if p["status"] == "closed"]
    return {"ledger": led, "summary": {
        "closed": len(closed), "won": sum(1 for p in closed if p["net_pnl"] > 0),
        "net": round(sum(p["net_pnl"] for p in closed), 2),
        "charges": round(sum(p["charges"] for p in closed), 2)}}


def api_news(q):
    sym = n.normalize_symbol(q.get("symbol", ""))
    n.lookup(sym)
    name, hl = news.headlines(sym, float(q.get("hours", 24)))
    try:
        mv = news.move(sym, n.now_ist())
    except n.NSEError:
        mv = None
    return {"symbol": sym, "query": name, "headlines": hl[:15], "move": mv,
            "deals": [x for x in deals.all_deals() if x["symbol"] == sym]}


def api_deals(q):
    rows = deals.all_deals()
    if q.get("symbol"):
        rows = [r for r in rows if r["symbol"] == n.normalize_symbol(q["symbol"])]
    rows.sort(key=lambda r: -r["value_cr"])
    return {"deals": rows[:200], "count": len(rows), "dates": sorted({r["date"] for r in rows})}


def api_config(q, body):
    """Save the user's limits to trader/config.json (only the known keys)."""
    cur = n.read_json(n.tpath("config.json"), {}) or {}
    for k in ("capital", "max_loss_per_trade", "daily_loss_limit", "max_trades_per_day", "min_reward_risk"):
        if k in body and body[k] not in ("", None):
            v = float(body[k])
            if v <= 0:
                raise n.NSEError("%s must be above zero" % k)
            cur[k] = int(v) if k in ("max_trades_per_day",) else v
    n.write_json(n.tpath("config.json"), cur)
    n.load_config()
    return api_status({})


GET = {"/api/live": api_live, "/api/status": api_status, "/api/scan": api_scan, "/api/analyze": api_analyze,
       "/api/paper": api_ledger, "/api/news": api_news, "/api/deals": api_deals}
POST = {"/api/paper/fill": api_paper, "/api/paper/update": api_paper_update,
        "/api/paper/close": api_paper_close, "/api/config": api_config}


class Handler(BaseHTTPRequestHandler):
    server_version = "nse-day-trader"

    def log_message(self, fmt, *args):
        if os.environ.get("NSE_WEB_LOG"):
            sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, default=str, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _route(self, table, body=None):
        u = urllib.parse.urlsplit(self.path)
        q = {k: v[-1] for k, v in urllib.parse.parse_qs(u.query).items()}
        fn = table.get(u.path)
        if fn is None:
            return self._send(404, {"error": "not found"})
        try:
            res = fn(q) if body is None else fn(q, body)
            self._send(200, res)
        except n.NSEError as e:
            self._send(400, {"error": str(e)})
        except Exception as e:     # show the problem in the page instead of a dead request
            traceback.print_exc()
            self._send(500, {"error": "%s: %s" % (type(e).__name__, e)})

    def do_GET(self):
        path = urllib.parse.urlsplit(self.path).path
        if path in STATIC:
            f, ctype = STATIC[path]
            with open(os.path.join(WEB, f), "rb") as fh:
                return self._send(200, fh.read(), ctype)
        return self._route(GET)

    def do_POST(self):
        # same-origin only: refuse a POST that another website's page sends to this computer
        origin = self.headers.get("Origin")
        host = self.headers.get("Host", "")
        if origin and urllib.parse.urlsplit(origin).netloc != host:
            return self._send(403, {"error": "cross-origin request refused"})
        if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
            return self._send(415, {"error": "send JSON"})
        try:
            ln = min(int(self.headers.get("Content-Length", 0)), 100000)
            body = json.loads(self.rfile.read(ln) or b"{}")
        except ValueError:
            return self._send(400, {"error": "bad JSON"})
        return self._route(POST, body)


def main():
    p = argparse.ArgumentParser(description="NSE Day Trader dashboard")
    p.add_argument("--port", type=int, default=8765)
    p.add_argument("--host", default="127.0.0.1", help="keep 127.0.0.1 unless you know why")
    p.add_argument("--trader-dir", help="the trader/ folder (default ./trader)")
    p.add_argument("--open", action="store_true", help="open the page in your browser")
    a = p.parse_args()
    if a.trader_dir:
        os.environ["NSE_TRADER_DIR"] = os.path.abspath(os.path.expanduser(a.trader_dir))
    srv = ThreadingHTTPServer((a.host, a.port), Handler)
    print("NSE Day Trader dashboard: http://%s:%d   (files in %s)" % (a.host, a.port, n.trader_dir()))
    print("Ctrl+C to stop. Paper trading only from this page.")
    if a.open:
        import webbrowser
        threading.Timer(1.0, webbrowser.open, ["http://%s:%d/" % (a.host, a.port)]).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")


if __name__ == "__main__":
    main()
