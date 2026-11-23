#!/usr/bin/env python3
"""NSE Risk Manager: PASS or BLOCK for every order in trader/orders.json.

  check.py                     check every order now
  check.py --now "2026-11-23 09:50"   check as of a past moment (replay / paper practice)
  check.py --json

Writes trader/risk.json. nse-broker sends only an order whose exact id passed here.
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

CHASE_R = 0.5          # the price may be at most this many R above the planned entry
NEAR_CIRCUIT = 0.85    # warn when today's move is 85% of the way to a 5/10/20% band


def today_stats(day):
    led = n.read_json(n.tpath(os.path.join("paper", "ledger.json")), {}) or {}
    pos = led.get("positions", [])
    live = [p for p in pos if p.get("status") in ("open", "pending")]
    todays = [p for p in pos if p.get("date") == day and p.get("status") in ("open", "pending", "closed")]
    realized = sum(p.get("net_pnl", 0) for p in todays if p.get("status") == "closed")
    return {"trades": len(todays), "open": len(live), "realized": round(realized, 2),
            "open_value": sum(p["qty"] * (p.get("fill") or p.get("limit") or 0) for p in live),
            "symbols_open": [p["symbol"] for p in live]}


def check_order(o, cfg, now, live=True):
    res = []

    def add(ok, name, text, hard=True):
        res.append({"check": name, "ok": bool(ok), "hard": hard, "text": text})

    d = n.parse_date(o["date"])
    entry, stop, target, q = float(o.get("price") or o["plan_entry"]), float(o["stop"]), float(o["target"]), int(o["qty"])
    add(stop < entry < target, "prices", "stop %.2f < entry %.2f < target %.2f" % (stop, entry, target))
    add(q > 0, "quantity", "%d shares" % q)
    info = n.lookup(o["symbol"])
    add(info["series"] == "EQ" or o["product"] == "CNC", "series",
        "series %s%s" % (info["series"], "" if info["series"] == "EQ" else ": trade-to-trade / SME, no intraday (MIS) allowed"))
    # money limits
    loss = float(o["loss_at_stop"])
    add(loss <= float(cfg["max_loss_per_trade"]) + 0.01, "max loss a trade",
        "loss at the stop %s (charges in) vs limit %s" % (n.inr(loss), n.inr(cfg["max_loss_per_trade"], 0)))
    st = today_stats(o["date"])
    room = float(cfg["daily_loss_limit"]) + min(st["realized"], 0)
    add(loss <= room + 0.01, "daily loss limit",
        "today so far %s; this trade can lose %s; daily limit %s" % (
            n.inr(st["realized"]), n.inr(loss), n.inr(cfg["daily_loss_limit"], 0)))
    add(st["trades"] < int(cfg["max_trades_per_day"]), "trades today",
        "%d taken, limit %d" % (st["trades"], cfg["max_trades_per_day"]))
    add(st["open"] < int(cfg["max_open_positions"]), "open positions",
        "%d open, limit %d" % (st["open"], cfg["max_open_positions"]))
    add(o["symbol"] not in st["symbols_open"], "no doubling up", "%s %s" % (
        o["symbol"], "already open" if o["symbol"] in st["symbols_open"] else "not already open"))
    rr = float(o["net_reward_risk"])
    add(rr >= float(cfg["min_reward_risk"]) - 1e-9, "reward:risk",
        "%.2f after charges, minimum %.2f" % (rr, float(cfg["min_reward_risk"])))
    lev = float(cfg["leverage"]) if cfg["product"] == "MIS" else 1.0
    value = q * entry
    cap = float(cfg["capital"]) * lev * float(cfg["max_position_pct"]) / 100
    add(value <= cap + 0.01, "position size", "%s vs cap %s (%g%% of capital x %gx)" % (
        n.inr(value), n.inr(cap), cfg["max_position_pct"], lev))
    bp = float(cfg["capital"]) * lev - st["open_value"]
    add(value <= bp + 0.01, "buying power", "needs %s, have %s" % (n.inr(value), n.inr(bp)))
    # time
    sess = n.session(d)
    if sess is None:
        add(False, "market open", "NSE is closed on %s (%s)" % (o["date"], n.closed_reason(d)))
        return res, None
    add(now.date() == d, "date", "order for %s, now %s" % (o["date"], now.date()))
    w0, w1 = (datetime.datetime.combine(d, n.parse_hhmm(x)) for x in cfg["entry_window"])
    add(w0 <= now <= w1, "entry window", "now %s, window %s to %s" % (n.clock(now), n.clock(w0), n.clock(w1)))
    flat = datetime.datetime.combine(d, n.parse_hhmm(o["flat_by"]))
    add(now < flat - datetime.timedelta(minutes=15), "time to flat-by", "%s until the %s exit" % (
        str(flat - now)[:-3] if flat > now else "no time", n.clock(flat)))
    # live price
    px = None
    if live:
        try:
            px, at = n.last_price(o["symbol"], now)
            r = float(o["risk_per_share"])
            add(px > stop, "above the stop", "last %.2f (%s) vs stop %.2f" % (px, n.clock(at), stop))
            add(px <= entry + CHASE_R * r, "not chasing", "last %.2f vs entry %.2f: %+.2f R%s" % (
                px, entry, (px - entry) / r, "" if px <= entry + CHASE_R * r else " (re-plan with nse-exit --entry)"))
            prev = n.daily(o["symbol"], d - datetime.timedelta(days=12), d - datetime.timedelta(days=1))
            if prev:
                chg = px / prev[-1].c - 1
                try:
                    band = n.price_band(o["symbol"])
                except n.NSEError:
                    band = "unknown"
                if band == "unknown":
                    add(True, "circuit distance", "%+.2f%% today; NSE band list unreachable" % (100 * chg), hard=False)
                elif band is None:
                    add(abs(chg) < 0.10 * NEAR_CIRCUIT, "circuit distance",
                        "%+.2f%% today; F&O stock (dynamic band, first step 10%%)" % (100 * chg), hard=False)
                else:
                    b = band / 100.0
                    add(chg < b * 0.97, "not at upper circuit", "%+.2f%% today, band %g%%" % (100 * chg, band))
                    add(abs(chg) < b * NEAR_CIRCUIT, "circuit distance",
                        "%+.2f%% today vs a %g%% band: a circuit can freeze your exit" % (100 * chg, band), hard=False)
                avgv = sum(b.v for b in prev[-10:]) / max(1, len(prev[-10:]))
                add(q <= 0.01 * avgv, "liquidity", "%d shares vs %d average daily volume (keep under 1%%)" % (
                    q, avgv), hard=False)
        except n.NSEError as e:
            add(False, "live price", "could not read a price: %s" % e)
    return res, px


def main():
    p = argparse.ArgumentParser(description="NSE risk manager")
    p.add_argument("--now")
    p.add_argument("--json", action="store_true")
    p.add_argument("--offline", action="store_true", help="skip the live price checks")
    a = p.parse_args()
    cfg = n.load_config()
    doc = n.read_json(n.tpath("orders.json"))
    if not doc or not doc.get("orders"):
        raise n.NSEError("no trader/orders.json: run /nse-budget --write first")
    now = n.parse_now(a.now)
    out = []
    for o in doc["orders"]:
        res, px = check_order(o, cfg, now, live=not a.offline)
        hard_fail = [r for r in res if r["hard"] and not r["ok"]]
        out.append({"id": o["id"], "symbol": o["symbol"], "verdict": "BLOCK" if hard_fail else "PASS",
                    "checks": res, "last_price": px, "checked_at": now.isoformat(sep=" "),
                    "paper": bool(cfg["paper"])})
    rdoc = {"results": out, "made": n.now_ist().isoformat(sep=" ")}
    n.write_json(n.tpath("risk.json"), rdoc)
    if a.json:
        print(json.dumps(rdoc, indent=1))
        return
    for r in out:
        print("%s  order %s, %s  (checked as of %s)" % (r["verdict"], r["id"], r["symbol"], r["checked_at"][:16]))
        for c in r["checks"]:
            mark = "ok  " if c["ok"] else ("FAIL" if c["hard"] else "warn")
            print("  %s %-18s %s" % (mark, c["check"], c["text"]))
        print()
    print("wrote trader/risk.json")
    if any(r["verdict"] == "PASS" for r in out):
        print("Next: /nse-broker to see the ticket. Nothing is sent until you say yes.")
    else:
        print("Blocked: fix the reason above. Never loosen a limit to make a trade fit.")


if __name__ == "__main__":
    n.main_guard(main)
