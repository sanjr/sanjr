#!/usr/bin/env python3
"""NSE Bulk & Block Deals: who bought and sold big blocks in the latest session.

  deals_cli.py                          every deal, biggest first
  deals_cli.py --symbol RELIANCE        one stock
  deals_cli.py --client "MORGAN"        a client name contains this
  deals_cli.py --side BUY --min-cr 10   buys of at least Rs 10 crore
  deals_cli.py --summary                net buy/sell value per stock
  deals_cli.py --watch-list nifty200    only stocks in a list

From NSE's public archive (bulk.csv: trades over 0.5% of a company's shares;
block.csv: block-window trades of Rs 10 crore or more). Public data, filed by
the exchange after the session; not a signal on its own.
"""

import argparse
import json
import os
import sys

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402
import deals  # noqa: E402


def main():
    p = argparse.ArgumentParser(description="NSE bulk and block deals")
    p.add_argument("--symbol")
    p.add_argument("--client")
    p.add_argument("--side", choices=("BUY", "SELL"))
    p.add_argument("--kind", choices=("bulk", "block"))
    p.add_argument("--min-cr", type=float, default=0)
    p.add_argument("--watch-list")
    p.add_argument("--summary", action="store_true")
    p.add_argument("--top", type=int, default=40)
    p.add_argument("--json", action="store_true")
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    rows = deals.all_deals()
    if not rows:
        raise n.NSEError("no deals: NSE's archive was unreachable or empty")
    dates = sorted({r["date"] for r in rows})
    if a.symbol:
        rows = [r for r in rows if r["symbol"] == n.normalize_symbol(a.symbol)]
    if a.client:
        rows = [r for r in rows if a.client.upper() in r["client"].upper()]
    if a.side:
        rows = [r for r in rows if r["side"] == a.side]
    if a.kind:
        rows = [r for r in rows if r["kind"] == a.kind]
    if a.watch_list:
        keep = set(n.universe(a.watch_list))
        rows = [r for r in rows if r["symbol"] in keep]
    rows = [r for r in rows if r["value_cr"] >= a.min_cr]
    rows.sort(key=lambda r: -r["value_cr"])
    summ = {}
    for r in rows:
        s = summ.setdefault(r["symbol"], {"symbol": r["symbol"], "buy_cr": 0.0, "sell_cr": 0.0, "deals": 0})
        s["buy_cr" if r["side"] == "BUY" else "sell_cr"] += r["value_cr"]
        s["deals"] += 1
    summary = sorted(({**v, "net_cr": round(v["buy_cr"] - v["sell_cr"], 2), "buy_cr": round(v["buy_cr"], 2),
                       "sell_cr": round(v["sell_cr"], 2)} for v in summ.values()), key=lambda v: -abs(v["net_cr"]))
    doc = {"dates": dates, "count": len(rows), "deals": rows, "summary": summary, "made": n.now_ist().isoformat(sep=" ")}
    if a.write:
        n.write_json(n.tpath("deals.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1))
        return
    print("NSE bulk & block deals, session %s: %d deals" % (", ".join(dates), len(rows)))
    if a.summary:
        print("  %-12s %10s %10s %10s %6s" % ("symbol", "buy cr", "sell cr", "net cr", "deals"))
        for s in summary[: a.top]:
            print("  %-12s %10.2f %10.2f %+10.2f %6d" % (s["symbol"], s["buy_cr"], s["sell_cr"], s["net_cr"], s["deals"]))
    else:
        for r in rows[: a.top]:
            print("  %-5s %-12s %-4s %12s @ %9.2f  Rs %8.2f cr  %s" % (
                r["kind"], r["symbol"], r["side"], "{:,}".format(r["qty"]), r["price"], r["value_cr"], r["client"][:45]))
    if len(rows) > a.top and not a.summary:
        print("  ... %d more (--top N)" % (len(rows) - a.top))


if __name__ == "__main__":
    n.main_guard(main)
