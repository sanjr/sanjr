#!/usr/bin/env python3
"""NSE Chart Scanner.

  scan.py universe [--list all]                 how many symbols a list holds
  scan.py daily [--list nifty500] [--date D]    end-of-day setups (run before the open)
  scan.py orb [--list nifty200] [--at 10:15]    opening-range breakouts so far today
  scan.py orb --date 2026-11-23 --at 10:15      ...or on a past session (replay)

Common flags: --top N, --json, --write (trader/scan.json), --workers N.
Lists: nifty50, nifty100, nifty200, nifty500, midcap150, smallcap250, bank,
all (every EQ-series NSE stock), a comma list (RELIANCE,TCS) or a file.
"""

import argparse
import datetime
import json
import os
import sys

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402

SETUPS = [
    ("breakout_20d", "20-day closing-high breakout"),
    ("bull_flag", "bull flag"),
    ("reclaim_ma20", "reclaimed the 20-day average"),
    ("oversold", "oversold (RSI under 30)"),
    ("oversold_bounce", "oversold bounce"),
]
LABEL = dict(SETUPS)


def progress(done, total):
    sys.stderr.write("  ... %d / %d\n" % (done, total))


# ------------------------------------------------------------------ daily setups

def daily_setups(bars):
    """bars: daily Bars up to the scan day (last one = the session scanned).
    Returns (setups, facts) or ([], facts)."""
    closes = [b.c for b in bars]
    if len(bars) < 25:
        return [], {"why": "fewer than 25 sessions of history"}
    c, pc = closes[-1], closes[-2]
    ma20, pma20 = n.sma(closes, 20), n.sma(closes[:-1], 20)
    r, pr = n.rsi(closes), n.rsi(closes[:-1])
    turnover = sum(b.c * b.v for b in bars[-20:]) / 20.0
    facts = {"close": c, "chg_pct": round(100 * (c / pc - 1), 2), "ma20": round(ma20, 2),
             "rsi14": round(r, 1) if r is not None else None,
             "turnover_cr": round(turnover / 1e7, 2), "date": bars[-1].t.date().isoformat()}
    out = []
    if c > max(closes[-21:-1]):
        out.append("breakout_20d")
    if c > ma20 and pc <= pma20:
        out.append("reclaim_ma20")
    if r is not None and r < 30:
        out.append("oversold")
    if pr is not None and pr < 30 and c > bars[-2].h:
        out.append("oversold_bounce")
    if len(closes) >= 12:
        pole = closes[-6] / closes[-11] - 1
        flag = bars[-5:]
        rng = (max(b.h for b in flag) - min(b.l for b in flag)) / c
        if pole >= 0.08 and rng <= 0.06 and c >= closes[-6] * 0.97 and "breakout_20d" not in out:
            out.append("bull_flag")
            facts["pole_pct"] = round(100 * pole, 1)
            facts["flag_range_pct"] = round(100 * rng, 1)
    return out, facts


def cmd_daily(a, cfg):
    now = n.parse_now(a.now)
    d = n.parse_date(a.date) or now.date()
    # the scan uses the last COMPLETED session on or before d
    last = d if (n.is_trading_day(d) and (d < now.date() or now.time() >= n.cont_end_for(d))) else n.prev_trading_day(d)
    syms = n.universe(a.list)
    if not syms:
        raise n.NSEError("no NSE symbols in %r" % a.list)
    start = last - datetime.timedelta(days=60)
    sys.stderr.write("daily scan: %d symbols, session %s\n" % (len(syms), last))
    res, err = n.fetch_many(lambda s: n.daily(s, start, last, today=now.date()), syms,
                            workers=a.workers, progress=progress)
    hits = []
    skipped = {"thin": 0, "cheap": 0, "short": 0, "stale": 0}
    for s in syms:
        bars = res.get(s)
        if not bars:
            continue
        if bars[-1].t.date() != last:
            skipped["stale"] += 1
            continue
        setups, f = daily_setups(bars)
        if "why" in f:
            skipped["short"] += 1
            continue
        if f["close"] < cfg["min_price"]:
            skipped["cheap"] += 1
            continue
        if f["turnover_cr"] < cfg["min_turnover_cr"]:
            skipped["thin"] += 1
            continue
        if a.setup and a.setup not in setups:
            continue
        if setups:
            hits.append(dict(symbol=s, setups=setups, **f))
    hits.sort(key=lambda h: (-len(h["setups"]), -h["turnover_cr"]))
    doc = {"kind": "daily", "session": last.isoformat(), "list": a.list, "scanned": len(syms),
           "with_data": len(res), "errors": len(err), "skipped": skipped,
           "filters": {"min_price": cfg["min_price"], "min_turnover_cr": cfg["min_turnover_cr"]},
           "hits": hits, "made": now.isoformat(sep=" ")}
    if err and a.verbose:
        doc["error_detail"] = err
    return doc


def print_daily(doc, top):
    print("Daily setups, NSE, session %s (%s list): %d scanned, %d with data, %d hits" % (
        doc["session"], doc["list"], doc["scanned"], doc["with_data"], len(doc["hits"])))
    sk = doc["skipped"]
    print("  filters: price >= Rs %s, 20-day avg turnover >= Rs %s cr  (dropped: %d thin, %d under price, %d short history, %d no bar that day)" % (
        doc["filters"]["min_price"], doc["filters"]["min_turnover_cr"], sk["thin"], sk["cheap"], sk["short"], sk["stale"]))
    if doc["errors"]:
        print("  %d symbols failed to load (rerun, or --verbose for detail)" % doc["errors"])
    counts = {}
    for h in doc["hits"]:
        for s in h["setups"]:
            counts[s] = counts.get(s, 0) + 1
    print("  " + ", ".join("%s %d" % (LABEL[k], counts.get(k, 0)) for k, _ in SETUPS))
    print()
    print("  %-12s %10s %7s %6s %9s  %s" % ("symbol", "close", "chg%", "RSI", "turn(cr)", "setups"))
    for h in doc["hits"][:top]:
        print("  %-12s %10.2f %+6.2f%% %6s %9.1f  %s" % (
            h["symbol"], h["close"], h["chg_pct"], h["rsi14"], h["turnover_cr"],
            ", ".join(LABEL[s] for s in h["setups"])))
    if len(doc["hits"]) > top:
        print("  ... %d more (--top N, or --json)" % (len(doc["hits"]) - top))


# ------------------------------------------------------------------ opening-range breakouts

def orb_check(bars, at, minutes):
    """bars: one session's continuous 5-minute bars closed by `at`.
    -> dict with status breakout / breakdown / inside / not-ready."""
    orr = n.opening_range(bars, minutes)
    if orr is None:
        return {"status": "not-ready"}
    oh, ol, k = orr
    first_up = next((i for i in range(k, len(bars)) if bars[i].c > oh), None)
    first_dn = next((i for i in range(k, len(bars)) if bars[i].c < ol), None)
    last = bars[-1]
    turnover = sum(b.c * b.v for b in bars)
    out = {"or_high": oh, "or_low": ol, "or_pct": round(100 * (oh - ol) / ol, 2), "last": last.c,
           "last_bar": n.clock(n.bar_end(last)), "turnover_cr": round(turnover / 1e7, 2),
           "open": bars[0].o}
    if first_up is not None and (first_dn is None or first_up < first_dn):
        b = bars[first_up]
        out.update(status="breakout", trigger_close=b.c, trigger_time=n.clock(n.bar_end(b)),
                   trigger_bar=n.slot_of(b.t.time()), over_pct=round(100 * (b.c / oh - 1), 2),
                   now_vs_or_pct=round(100 * (last.c / oh - 1), 2), still_above=last.c > oh)
    elif first_dn is not None:
        b = bars[first_dn]
        out.update(status="breakdown", trigger_close=b.c, trigger_time=n.clock(n.bar_end(b)),
                   trigger_bar=n.slot_of(b.t.time()), under_pct=round(100 * (1 - b.c / ol), 2))
    else:
        out.update(status="inside")
    return out


def cmd_orb(a, cfg):
    now = n.parse_now(a.now)
    d = n.parse_date(a.date) or now.date()
    s = n.session(d)
    if s is None:
        raise n.NSEError("NSE is closed on %s (%s). Use --date for a past session." % (
            n.day_label(d), n.closed_reason(d) or "special"))
    if a.at:
        at = datetime.datetime.combine(d, n.parse_hhmm(a.at, "--at"))
    elif d == now.date():
        at = now
    else:
        at = datetime.datetime.combine(d, s[1])
    if d == now.date() and at > now:
        raise n.NSEError("--at %s is in the future (now %s)" % (n.clock(at), n.clock(now)))
    at = min(at, datetime.datetime.combine(d, s[1]))      # after the close, scan as of the close
    or_end = datetime.datetime.combine(d, s[0]) + datetime.timedelta(minutes=a.minutes)
    if at < or_end:
        raise n.NSEError("the %d-minute opening range is not finished until %s" % (a.minutes, n.clock(or_end)))
    syms = n.universe(a.list)
    sys.stderr.write("ORB scan: %d symbols, %s at %s\n" % (len(syms), d, n.clock(at)))
    res, err = n.fetch_many(lambda x: n.closed_bars(n.continuous(n.history(x, d, d, today=now.date())), at),
                            syms, workers=a.workers, progress=progress)
    rows, counts = [], {"breakout": 0, "breakdown": 0, "inside": 0, "not-ready": 0, "no-data": 0, "filtered": 0}
    for x in syms:
        bars = res.get(x)
        if not bars:
            counts["no-data"] += 1
            continue
        r = orb_check(bars, at, a.minutes)
        if r["status"] != "not-ready" and (r["last"] < cfg["min_price"] or r["turnover_cr"] < a.min_turnover):
            counts["filtered"] += 1
            continue
        counts[r["status"]] += 1
        if r["status"] == "breakout":
            rows.append(dict(symbol=x, **r))
    rows.sort(key=lambda r: (not r["still_above"], -r["turnover_cr"]))
    doc = {"kind": "orb", "date": d.isoformat(), "at": at.strftime("%H:%M"), "minutes": a.minutes,
           "list": a.list, "scanned": len(syms), "counts": counts, "errors": len(err),
           "filters": {"min_price": cfg["min_price"], "min_turnover_cr_so_far": a.min_turnover},
           "hits": rows, "made": now.isoformat(sep=" ")}
    if err and a.verbose:
        doc["error_detail"] = err
    return doc


def print_orb(doc, top):
    c = doc["counts"]
    print("Opening-range breakouts, NSE %s at %s (%d-minute range, %s list)" % (
        doc["date"], n.clock(n.parse_hhmm(doc["at"])), doc["minutes"], doc["list"]))
    print("  %d scanned: %d closed above the range, %d below, %d inside, %d filtered (price < Rs %s or turnover so far < Rs %s cr), %d no data" % (
        doc["scanned"], c["breakout"], c["breakdown"], c["inside"], c["filtered"],
        doc["filters"]["min_price"], doc["filters"]["min_turnover_cr_so_far"], c["no-data"]))
    if doc["errors"]:
        print("  %d symbols failed to load" % doc["errors"])
    print()
    print("  %-12s %9s %9s %9s %-9s %7s %8s %9s" % ("symbol", "OR low", "OR high", "trigger", "at", "over%", "last", "turn(cr)"))
    for r in doc["hits"][:top]:
        print("  %-12s %9.2f %9.2f %9.2f %-9s %+6.2f%% %8.2f %9.1f%s" % (
            r["symbol"], r["or_low"], r["or_high"], r["trigger_close"], r["trigger_time"], r["over_pct"],
            r["last"], r["turnover_cr"], "" if r["still_above"] else "  (back inside)"))
    if len(doc["hits"]) > top:
        print("  ... %d more (--top N, or --json)" % (len(doc["hits"]) - top))
    print()
    print("Next: /nse-entry SYMBOL to time the entry, /nse-news SYMBOL for the headlines.")


def cmd_universe(a):
    syms = n.universe(a.list)
    print("%s: %d NSE symbols" % (a.list, len(syms)))
    print("  " + ", ".join(syms[:40]) + (" ..." if len(syms) > 40 else ""))
    return {"list": a.list, "count": len(syms), "symbols": syms}


def main():
    p = argparse.ArgumentParser(description="NSE chart scanner")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("universe", "daily", "orb"):
        q = sub.add_parser(name)
        q.add_argument("--list", default="nifty200" if name != "universe" else "all")
        q.add_argument("--json", action="store_true")
        q.add_argument("--write", action="store_true")
        q.add_argument("--top", type=int, default=30)
        q.add_argument("--workers", type=int, default=16)
        q.add_argument("--now")
        q.add_argument("--date")
        q.add_argument("--verbose", action="store_true")
        if name == "daily":
            q.add_argument("--setup", choices=[k for k, _ in SETUPS])
        if name == "orb":
            q.add_argument("--at")
            q.add_argument("--minutes", type=int, default=15, choices=(5, 15, 30))
            q.add_argument("--min-turnover", type=float, default=1.0,
                           help="turnover so far today, Rs crore (default 1)")
    a = p.parse_args()
    cfg = n.load_config()
    if a.cmd == "universe":
        doc = cmd_universe(a)
        return
    doc = cmd_daily(a, cfg) if a.cmd == "daily" else cmd_orb(a, cfg)
    if a.write:
        n.write_json(n.tpath("scan.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1, default=str))
    else:
        (print_daily if a.cmd == "daily" else print_orb)(doc, a.top)
        if a.write:
            print("wrote trader/scan.json")


if __name__ == "__main__":
    n.main_guard(main)
