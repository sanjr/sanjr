#!/usr/bin/env python3
"""Live end-to-end check over a whole list of NSE stocks (needs the internet).

  python3 tests/live_universe.py --list all --date 2026-11-23 --at 10:15 [--tm 40]

For every stock: load the session's 5-minute bars, run the scanner's ORB check
and the entry timer at --at, and for each triggered stock build the exit plan,
size it, and run the risk checks offline. The Time Machine runs on the first
--tm triggered stocks. Prints counts and every exception with its symbol, and
exits 1 if any stock raised something other than a clean NSEError.
"""

import argparse
import collections
import datetime
import importlib.util
import os
import sys
import tempfile
import time
import traceback

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
import nsecore as n  # noqa: E402


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


scan = load("scan", "skills/nse-scanner/scan.py")
entry = load("entry", "skills/nse-entry/entry.py")
exitp = load("exitp", "skills/nse-exit/exit.py")
tm = load("tm", "skills/nse-timemachine/timemachine.py")
size = load("size", "skills/nse-budget/size.py")
risk = load("risk", "skills/nse-risk/check.py")


class A(object):
    def __init__(self, **kw):
        self.__dict__.update(kw)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--list", default="nifty200")
    p.add_argument("--date", required=True)
    p.add_argument("--at", default="10:15")
    p.add_argument("--tm", type=int, default=30)
    p.add_argument("--workers", type=int, default=16)
    a = p.parse_args()
    d = n.parse_date(a.date)
    now = datetime.datetime.combine(d, n.parse_hhmm(a.at))
    cfg = n.load_config()
    syms = n.universe(a.list)
    t0 = time.time()
    print("live check: %d symbols (%s), %s at %s" % (len(syms), a.list, d, a.at))
    res, err = n.fetch_many(lambda s: n.continuous(n.history(s, d, d)), syms, workers=a.workers)
    print("  bars loaded for %d, failed %d (%.0fs)" % (len(res), len(err), time.time() - t0))
    crashes = []
    stats = collections.Counter()
    barcount = collections.Counter()
    triggered = []
    for s in syms:
        bars = res.get(s)
        if bars is None:
            stats["load-error"] += 1
            continue
        barcount[len(bars)] += 1
        try:
            closed = n.closed_bars(bars, now)
            r = scan.orb_check(closed, now, 15)
            stats["orb-" + r["status"]] += 1
            doc = entry.evaluate(s, closed, d, now, {"kind": "orb"}, 15, cfg)
            stats["entry-" + doc["status"]] += 1
            # real contradictions only: entry triggered where the scanner saw no breakout,
            # or the scanner saw a breakout while entry still says waiting
            if (doc["status"] == "triggered" and r["status"] != "breakout") or \
                    (r["status"] == "breakout" and doc["status"] == "waiting"):
                crashes.append((s, "scan/entry", "scanner %s vs entry %s: %s" % (r["status"], doc["status"], doc.get("why"))))
            if doc["status"] == "triggered":
                triggered.append((s, doc))
        except n.NSEError:
            stats["clean-error"] += 1
        except Exception:
            crashes.append((s, "scan/entry", traceback.format_exc()))
    print("  bars per stock:", dict(sorted(barcount.items(), key=lambda x: -x[1])[:6]))
    # exit -> budget -> risk for every triggered stock, in a scratch trader dir
    tmp = tempfile.mkdtemp(prefix="nsedt-")
    os.environ["NSE_TRADER_DIR"] = tmp
    for s, doc in triggered:
        try:
            n.write_json(os.path.join(tmp, "entry.json"), doc)
            plan = exitp.build(A(symbol=None, entry=None, or_high=None, or_low=None, entry_time=None, stop=None,
                                 target=None, date=None, flat_by=None), cfg)
            stats["plan-ok"] += 1
            sz = size.size(plan, cfg)
            stats["sized"] += 1
            o = {"symbol": s, "date": plan["date"], "qty": sz["qty"], "price": plan["entry"], "plan_entry": plan["entry"],
                 "stop": plan["stop"], "target": plan["target"], "flat_by": plan["flat_by"], "product": cfg["product"],
                 "loss_at_stop": sz["loss_at_stop"], "net_reward_risk": sz["net_reward_risk"],
                 "risk_per_share": plan["risk_per_share"]}
            checks, _ = risk.check_order(o, cfg, now, live=False)
            v = "PASS" if all(c["ok"] or not c["hard"] for c in checks) else "BLOCK"
            stats["risk-" + v] += 1
            if sz["loss_at_stop"] > cfg["max_loss_per_trade"] + 0.01:
                crashes.append((s, "budget", "loss %.2f over the limit" % sz["loss_at_stop"]))
        except n.NSEError as e:
            stats["plan/size refused: " + str(e).split(":")[0][:40]] += 1
        except Exception:
            crashes.append((s, "exit/budget/risk", traceback.format_exc()))
    # time machine on a sample
    ran = 0
    for s, doc in triggered[: a.tm]:
        try:
            n.write_json(os.path.join(tmp, "entry.json"), doc)
            plan = exitp.build(A(symbol=None, entry=None, or_high=None, or_low=None, entry_time=None, stop=None,
                                 target=None, date=None, flat_by=None), cfg)
            n.write_json(os.path.join(tmp, "plan.json"), plan)
            out = tm.run(A(symbol=None, until=None, sessions=59, replays=2000, seed=19, window=2))
            mc = out["monte_carlo"]
            tot = mc["p_target"] + mc["p_stop"] + mc["p_neither"]
            if abs(tot - 1) > 0.002:
                crashes.append((s, "timemachine", "probabilities sum to %.4f" % tot))
            ran += 1
            stats["tm-ok"] += 1
        except n.NSEError as e:
            stats["tm refused: " + str(e)[:50]] += 1
        except Exception:
            crashes.append((s, "timemachine", traceback.format_exc()))
    print("  results:")
    for k, v in sorted(stats.items()):
        print("    %-45s %d" % (k, v))
    print("  time machine ran on %d stocks" % ran)
    print("  total %.0fs" % (time.time() - t0))
    if crashes:
        print("CRASHES: %d" % len(crashes))
        for s, where, tb in crashes[:10]:
            print("--- %s in %s\n%s" % (s, where, tb))
        return 1
    print("OK: no crashes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
