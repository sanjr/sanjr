#!/usr/bin/env python3
"""NSE Price Alerts: rings once when a price, a stop, a target or a time is hit.

  alerts.py add --from-plan                  stop, target and flat-by from trader/plan.json
  alerts.py add SYMBOL above PRICE [--note "..."]
  alerts.py add SYMBOL below PRICE
  alerts.py add time HH:MM [--note "..."]     a clock alert (India time)
  alerts.py add open                          the 9:15 AM bell, next session
  alerts.py check                             ring what hit since each alert was set, once
  alerts.py watch [--every 60]                keep checking until the close
  alerts.py list | clear [--all]

Price alerts read 1-minute bars, so a touch between two checks is not missed.
Add --now "YYYY-MM-DD HH:MM" to practise on a past session.
"""

import argparse
import datetime
import os
import sys
import time

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402


def path():
    return n.tpath("alerts.json")


def load():
    return n.read_json(path(), {"alerts": []}) or {"alerts": []}


def save(doc):
    n.write_json(path(), doc)


def next_id(doc):
    return "A%03d" % (1 + max([int(a["id"][1:]) for a in doc["alerts"]] or [0]))


def add(doc, **kw):
    kw["id"] = next_id(doc)
    kw["fired"] = None
    doc["alerts"].append(kw)
    return kw


def cmd_add(a, now):
    doc = load()
    made = []
    created = now.strftime("%Y-%m-%d %H:%M")
    if a.what == ["--from-plan"] or a.from_plan:
        p = n.read_json(n.tpath("plan.json"))
        if not p:
            raise n.NSEError("no trader/plan.json: run /nse-exit --write first")
        made.append(add(doc, kind="below", symbol=p["symbol"], price=p["stop"], created=created,
                        date=p["date"], note="STOP %.2f: get out (the plan's stop)" % p["stop"]))
        made.append(add(doc, kind="above", symbol=p["symbol"], price=p["target"], created=created,
                        date=p["date"], note="TARGET %.2f: take it (the plan's target)" % p["target"]))
        made.append(add(doc, kind="time", at="%s %s" % (p["date"], p["flat_by"]), created=created,
                        note="FLAT BY %s: close %s whatever it is doing" % (p["flat_by"], p["symbol"])))
    else:
        w = a.what
        if len(w) == 1 and w[0] == "open":
            d = now.date() if (n.is_trading_day(now.date()) and now.time() < n.OPEN) else n.next_trading_day(now.date())
            made.append(add(doc, kind="time", at="%s 09:15" % d, created=created, note="NSE opening bell"))
        elif len(w) == 2 and w[0] == "time":
            t = n.parse_hhmm(w[1])
            d = now.date() if now.time() < t else now.date() + datetime.timedelta(days=1)
            made.append(add(doc, kind="time", at="%s %s" % (d, t.strftime("%H:%M")), created=created,
                            note=a.note or "time %s" % t.strftime("%H:%M")))
        elif len(w) == 3 and w[1].lower() in ("above", "below"):
            sym = n.normalize_symbol(w[0])
            n.lookup(sym)
            try:
                price = float(w[2])
            except ValueError:
                raise n.NSEError("price must be a number")
            made.append(add(doc, kind=w[1].lower(), symbol=sym, price=price, created=created,
                            date=now.date().isoformat(), note=a.note or "%s %s %.2f" % (sym, w[1].lower(), price)))
        else:
            raise n.NSEError("add --from-plan | add SYMBOL above|below PRICE | add time HH:MM | add open")
    save(doc)
    for m in made:
        print("added %s: %s" % (m["id"], describe(m)))


def describe(x):
    if x["kind"] == "time":
        return "at %s IST, %s" % (x["at"], x["note"])
    return "%s %s %.2f, %s" % (x["symbol"], x["kind"], x["price"], x["note"])


def check(now):
    """Ring every alert that hit. Returns the list of rung alerts."""
    doc = load()
    rung = []
    live = [x for x in doc["alerts"] if not x["fired"]]
    bars_cache = {}
    for x in live:
        if x["kind"] == "time":
            at = datetime.datetime.strptime(x["at"], "%Y-%m-%d %H:%M")
            if now >= at:
                x["fired"] = now.strftime("%Y-%m-%d %H:%M")
                x["fired_text"] = x["note"]
                rung.append(x)
            continue
        created = datetime.datetime.strptime(x["created"], "%Y-%m-%d %H:%M")
        d = now.date()
        if not n.is_trading_day(d) or now.time() < n.OPEN:
            continue
        if x["symbol"] not in bars_cache:
            bars_cache[x["symbol"]] = n.closed_bars(n.history(x["symbol"], d, d, minutes=1), now)
        since = max(created, datetime.datetime.combine(d, n.OPEN))
        for b in bars_cache[x["symbol"]]:
            if b.t < since or b.v <= 0:
                continue
            if (x["kind"] == "above" and b.h >= x["price"]) or (x["kind"] == "below" and b.l <= x["price"]):
                x["fired"] = n.bar_end(b).strftime("%Y-%m-%d %H:%M")
                x["fired_text"] = "%s: %s traded %s %.2f in the %s minute (high %.2f, low %.2f)" % (
                    x["note"], x["symbol"], "at or above" if x["kind"] == "above" else "at or below",
                    x["price"], n.clock(b.t), b.h, b.l)
                rung.append(x)
                break
    save(doc)
    return rung, [x for x in doc["alerts"] if not x["fired"]]


def ring(rung):
    for x in rung:
        sys.stdout.write("\a")
        print("RING %s %s  %s" % (x["id"], x["fired"][11:], x["fired_text"]))
    sys.stdout.flush()


def main():
    p = argparse.ArgumentParser(description="NSE price alerts")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--now")
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("add", parents=[common])
    q.add_argument("what", nargs="*")
    q.add_argument("--from-plan", action="store_true")
    q.add_argument("--note")
    sub.add_parser("check", parents=[common])
    q = sub.add_parser("watch", parents=[common])
    q.add_argument("--every", type=int, default=60)
    sub.add_parser("list", parents=[common])
    q = sub.add_parser("clear", parents=[common])
    q.add_argument("--all", action="store_true")
    a = p.parse_args()
    now = n.parse_now(a.now)
    if a.cmd == "add":
        cmd_add(a, now)
    elif a.cmd == "list":
        doc = load()
        if not doc["alerts"]:
            print("no alerts")
        for x in doc["alerts"]:
            print("%s %-8s %s" % (x["id"], "rang " + x["fired"][11:] if x["fired"] else "waiting", describe(x)))
    elif a.cmd == "clear":
        doc = load()
        doc["alerts"] = [] if a.all else [x for x in doc["alerts"] if not x["fired"]]
        save(doc)
        print("cleared %s alerts" % ("all" if a.all else "rung"))
    elif a.cmd == "check":
        rung, left = check(now)
        ring(rung)
        print("%d rang, %d still waiting" % (len(rung), len(left)))
    else:
        while True:
            now = n.now_ist()
            rung, left = check(now)
            ring(rung)
            if not left:
                print("all alerts have rung")
                return
            st, txt = n.market_status(now)
            if st == "closed" and not any(x["kind"] == "time" for x in left):
                print("market closed (%s); %d alerts still waiting" % (txt, len(left)))
                return
            time.sleep(max(15, a.every))


if __name__ == "__main__":
    n.main_guard(main)
