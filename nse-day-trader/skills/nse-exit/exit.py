#!/usr/bin/env python3
"""NSE Exit Planner: the stop and the target, set before the entry.

  exit.py plan [--stop or-mid|or-low|price:X|pct:X|atr:K] [--target 2R|1.5R|price:X] [--write]
  exit.py plan --symbol TCS --entry 2443.6 --or-high 2434.4 --or-low 2404.9 --date 2026-11-23
  exit.py plan --entry 2450                      re-plan a late entry at today's price
  exit.py show                                   the current trader/plan.json

Reads trader/entry.json unless you give --symbol and --entry. Long side only.
Prices round to the stock's NSE tick: the stop down (away from the entry),
the target up.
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

MIN_RISK_PCT = 0.15      # tighter than this, normal noise and the spread stop you out
MAX_RISK_PCT = 4.0       # wider than this is not a day trade


def build(a, cfg):
    e = None if a.symbol else n.read_json(n.tpath("entry.json"))
    if e is None and not a.symbol:
        raise n.NSEError("no trader/entry.json: run /nse-entry first, or give --symbol and --entry")
    if e is not None and e.get("status") != "triggered" and a.entry is None:
        raise n.NSEError("trader/entry.json says %s for %s (%s). Pass --entry PRICE to plan ahead." % (
            e.get("status"), e.get("symbol"), e.get("why", "")))
    sym = n.normalize_symbol(a.symbol or e["symbol"])
    info = n.lookup(sym)
    tick = info["tick"]
    d = n.parse_date(a.date) or (n.parse_date(e["date"]) if e else n.now_ist().date())
    sess = n.session(d)
    if sess is None:
        raise n.NSEError("NSE is closed on %s" % n.day_label(d))
    entry = float(a.entry) if a.entry is not None else float(e["entry"])
    oh = a.or_high if a.or_high is not None else (e or {}).get("or_high")
    ol = a.or_low if a.or_low is not None else (e or {}).get("or_low")
    setup = (e or {}).get("setup", "orb" if oh else "level")
    entry_time = a.entry_time or (e or {}).get("trigger_time")
    if a.entry is not None and e is not None and float(a.entry) != float(e.get("entry") or 0):
        entry_time = a.entry_time or n.clock(n.now_ist()) if d == n.now_ist().date() else a.entry_time
    stop_rule = a.stop or ("or-mid" if oh and ol else None)
    if not stop_rule:
        raise n.NSEError("a level setup has no opening range: name a stop (--stop price:X, pct:X or atr:K)")

    # ---------------- the stop
    why = ""
    r = stop_rule.lower()
    if r in ("or-mid", "or-low"):
        if not (oh and ol):
            raise n.NSEError("--stop %s needs the opening range (--or-high and --or-low)" % r)
        raw = (oh + ol) / 2 if r == "or-mid" else ol
        why = ("opening-range midpoint (%.2f + %.2f) / 2 = %.3f" % (oh, ol, raw)) if r == "or-mid" else \
            "opening-range low %.2f" % ol
    elif r.startswith("price:"):
        raw = float(r.split(":", 1)[1])
        why = "your price"
    elif r.startswith("pct:"):
        pct = float(r.split(":", 1)[1])
        raw = entry * (1 - pct / 100.0)
        why = "%g%% under the entry" % pct
    elif r.startswith("atr:"):
        k = float(r.split(":", 1)[1])
        bars = n.continuous(n.history(sym, n.prev_trading_day(d), d))
        cut = datetime.datetime.combine(d, n.parse_hhmm(_hhmm(entry_time) if entry_time else "15:15"))
        bars = [b for b in bars if n.bar_end(b) <= cut]
        v = n.atr(bars, 14)
        if not v:
            raise n.NSEError("not enough bars for an ATR stop")
        raw = entry - k * v
        why = "%g x 14-bar ATR (%.2f) under the entry" % (k, v)
    else:
        raise n.NSEError("--stop is or-mid, or-low, price:X, pct:X or atr:K")
    stop = n.round_tick(raw, tick, "down")
    if stop >= entry:
        raise n.NSEError("the stop %.2f is at or above the entry %.2f: no trade (the price is already under your stop)" % (stop, entry))
    risk = round(entry - stop, 2)
    rp = 100 * risk / entry
    if rp < MIN_RISK_PCT or risk < 2 * tick:
        raise n.NSEError("risk %.2f a share (%.2f%%) is too tight: under %.2f%% normal noise stops you out. Use a wider stop." % (
            risk, rp, MIN_RISK_PCT))
    warn = []
    if rp > MAX_RISK_PCT:
        warn.append("the stop is %.1f%% away: wide for a day trade, so the position will be small" % rp)

    # ---------------- the target
    t = (a.target or "2R").strip().lower()
    if t.endswith("r"):
        rr = float(t[:-1])
        if rr <= 0:
            raise n.NSEError("target R must be above zero")
        target = n.round_tick(entry + rr * risk, tick, "up")
        twhy = "%gR (%g x the risk)" % (rr, rr)
    elif t.startswith("price:"):
        target = n.round_tick(float(t.split(":", 1)[1]), tick, "nearest")
        twhy = "your price"
    else:
        raise n.NSEError("--target is like 2R, 1.5R or price:X")
    if target <= entry:
        raise n.NSEError("the target %.2f is at or below the entry %.2f" % (target, entry))
    reward = round(target - entry, 2)

    flat = n.parse_hhmm(a.flat_by or cfg["flat_by"], "flat_by")
    if flat > sess[1]:
        flat = (datetime.datetime.combine(d, sess[1]) - datetime.timedelta(minutes=10)).time()
        warn.append("flat-by moved to %s: continuous trading ends %s" % (n.clock(flat), n.clock(sess[1])))
    if entry_time and n.parse_hhmm(_hhmm(entry_time)) >= flat:
        raise n.NSEError("the entry at %s is at or after the flat-by time %s" % (entry_time, n.clock(flat)))
    return {
        "symbol": sym, "date": d.isoformat(), "side": "buy", "setup": setup, "tick": tick,
        "entry": entry, "entry_time": entry_time, "entry_bar": (e or {}).get("trigger_bar"),
        "or_high": oh, "or_low": ol, "or_minutes": (e or {}).get("or_minutes", 15),
        "stop": stop, "stop_rule": stop_rule, "stop_why": why,
        "target": target, "target_rule": a.target or "2R", "target_why": twhy,
        "risk_per_share": risk, "risk_pct": round(rp, 2), "reward_per_share": reward,
        "reward_risk": round(reward / risk, 2), "flat_by": flat.strftime("%H:%M"),
        "warnings": warn, "made": n.now_ist().isoformat(sep=" "),
    }


def _hhmm(text):
    """'9:45 AM' or '09:45' -> '09:45'."""
    s = str(text).strip().upper()
    if s.endswith("AM") or s.endswith("PM"):
        t = datetime.datetime.strptime(s.replace(" ", ""), "%I:%M%p")
        return t.strftime("%H:%M")
    return s


def report(p):
    print("Exit plan: %s long, %s, %s" % (p["symbol"], p["date"], "opening-range breakout" if p["setup"] == "orb" else "level"))
    print("  Entry         Rs %.2f%s" % (p["entry"], (" at " + p["entry_time"]) if p.get("entry_time") else ""))
    print("  Stop          Rs %.2f  %s, rounded down to the Rs %g tick" % (p["stop"], p["stop_why"], p["tick"]))
    print("  Target        Rs %.2f  %s" % (p["target"], p["target_why"]))
    print("  Risk a share  Rs %.2f (%.2f%% of the entry)" % (p["risk_per_share"], p["risk_pct"]))
    print("  Reward:risk   %.2f (before charges; nse-budget adds them)" % p["reward_risk"])
    print("  Flat by       %s IST, win or lose: MIS positions do not stay overnight" % n.clock(n.parse_hhmm(p["flat_by"])))
    for w in p.get("warnings", []):
        print("  note: " + w)
    print("  A stop is a plan, not a guarantee: a fast market or a circuit can fill past it.")


def main():
    p = argparse.ArgumentParser(description="NSE exit planner")
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("plan")
    q.add_argument("--stop")
    q.add_argument("--target")
    q.add_argument("--symbol")
    q.add_argument("--entry", type=float)
    q.add_argument("--entry-time")
    q.add_argument("--or-high", type=float)
    q.add_argument("--or-low", type=float)
    q.add_argument("--date")
    q.add_argument("--flat-by")
    q.add_argument("--write", action="store_true")
    q.add_argument("--json", action="store_true")
    sub.add_parser("show")
    a = p.parse_args()
    if a.cmd == "show":
        doc = n.read_json(n.tpath("plan.json"))
        if not doc:
            raise n.NSEError("no trader/plan.json yet: run exit.py plan --write")
        report(doc)
        return
    doc = build(a, n.load_config())
    if a.write:
        n.write_json(n.tpath("plan.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1))
    else:
        report(doc)
        if a.write:
            print("wrote trader/plan.json")
        print("Next: /nse-timemachine to replay it, then /nse-budget to size it.")


if __name__ == "__main__":
    n.main_guard(main)
