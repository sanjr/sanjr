#!/usr/bin/env python3
"""NSE Entry Timer: waiting / triggered / expired, bar by bar.

  entry.py check SYMBOL [--setup orb|level:PRICE] [--minutes 15] [--write]
  entry.py watch SYMBOL [--every 30] [--max-minutes 300]     poll until it triggers
  entry.py check SYMBOL --date 2026-11-23 --now 10:15        replay a past session
  entry.py watch SYMBOL --date 2026-11-23 --replay           step a past session bar by bar
  entry.py show                                              the current trader/entry.json

Long side only. A bar counts only once its 5 minutes are over.
"""

import argparse
import datetime
import json
import os
import sys
import time

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402

FRESH_BARS = 2      # a trigger this many bars old or newer is "fresh"


def parse_setup(text):
    t = (text or "orb").strip().lower()
    if t == "orb":
        return {"kind": "orb"}
    if t.startswith("level:"):
        try:
            lv = float(t.split(":", 1)[1])
        except ValueError:
            raise n.NSEError("--setup level:PRICE wants a number, e.g. level:1385.5")
        if lv <= 0:
            raise n.NSEError("level must be above zero")
        return {"kind": "level", "level": lv}
    raise n.NSEError("--setup is orb or level:PRICE")


def evaluate(symbol, bars, d, now, setup, minutes, cfg):
    """The state machine. bars: the session's continuous 5-minute bars closed by now."""
    sess = n.session(d)
    w0, w1 = (datetime.datetime.combine(d, n.parse_hhmm(x, "entry_window")) for x in cfg["entry_window"])
    w1 = min(w1, datetime.datetime.combine(d, sess[1]) - datetime.timedelta(minutes=15))
    doc = {"symbol": symbol, "date": d.isoformat(), "now": now.strftime("%Y-%m-%d %H:%M"),
           "setup": setup["kind"], "bar_minutes": n.BAR_MIN, "entry_window": [w0.strftime("%H:%M"), w1.strftime("%H:%M")],
           "side": "buy"}
    if setup["kind"] == "orb":
        doc["or_minutes"] = minutes
        or_end = datetime.datetime.combine(d, sess[0]) + datetime.timedelta(minutes=minutes)
        if now < or_end:
            doc.update(status="waiting", why="the %d-minute opening range is still forming (done at %s)" % (
                minutes, n.clock(or_end)))
            return doc
        orr = n.opening_range(bars, minutes)
        if orr is None:
            doc.update(status="expired", why="no trades in the first %d minutes: too thin for an opening-range setup" % minutes)
            return doc
        oh, ol, k = orr
        if k < minutes // n.BAR_MIN:
            doc["note"] = "thin stock: only %d of %d opening-range bars traded" % (k, minutes // n.BAR_MIN)
        doc.update(or_high=oh, or_low=ol, or_mid=round((oh + ol) / 2, 2))
        level = oh
    else:
        level = setup["level"]
        doc["level"] = level
        k = 0
    last = bars[-1] if bars else None
    if last:
        doc["last"] = last.c
        doc["last_bar_end"] = n.clock(n.bar_end(last))
    # first close above the level, inside the entry window
    # (a level must be crossed from below: the bar before closed at or under it)
    trig = None
    for i in range(k, len(bars)):
        end = n.bar_end(bars[i])
        if end < w0:
            continue
        if bars[i].c > level:
            if setup["kind"] == "level":
                before = bars[i - 1].c if i > 0 else bars[i].o
                if before > level:
                    continue
            trig = i
            break
    if setup["kind"] == "orb":
        # broke down first? then the long breakout is off for the day
        dn = next((i for i in range(k, len(bars)) if bars[i].c < doc["or_low"]), None)
        if dn is not None and (trig is None or dn < trig):
            doc.update(status="expired", why="closed below the opening range at %s (%.2f < %.2f) before any breakout" % (
                n.clock(n.bar_end(bars[dn])), bars[dn].c, doc["or_low"]))
            return doc
    if trig is None:
        if now >= w1:
            doc.update(status="expired", why="no 5-minute close above %.2f by the end of the entry window (%s)" % (
                level, n.clock(w1)))
        else:
            gap = (level - last.c) / last.c * 100 if last else None
            doc.update(status="waiting", why="no 5-minute close above %.2f yet%s; window open until %s" % (
                level, (" (last %.2f, %.2f%% below)" % (last.c, gap)) if last else "", n.clock(w1)))
        return doc
    b = bars[trig]
    age = len(bars) - 1 - trig
    doc.update(status="triggered", entry=b.c, trigger_time=n.clock(n.bar_end(b)),
               trigger_bar=n.slot_of(b.t.time()), bars_since=age, fresh=age < FRESH_BARS,
               over_pct=round(100 * (b.c / level - 1), 2))
    if setup["kind"] == "orb":
        fail = next((i for i in range(trig + 1, len(bars)) if bars[i].c < doc["or_mid"]), None)
        if fail is not None:
            doc.update(status="expired", why="triggered at %s (%.2f) but closed back under the range midpoint %.2f at %s: failed breakout" % (
                doc["trigger_time"], b.c, doc["or_mid"], n.clock(n.bar_end(bars[fail]))))
            return doc
    if n.bar_end(b) > w1:
        doc.update(status="expired", why="the first close above %.2f came at %s, after the entry window" % (level, doc["trigger_time"]))
        return doc
    if age >= FRESH_BARS:
        doc["why"] = ("triggered at %s (close %.2f), %d bars ago; the last close is %.2f (%+.2f%% from the trigger). "
                      "A late entry pays more: plan from the trigger or pass --entry to nse-exit."
                      % (doc["trigger_time"], b.c, age, last.c, 100 * (last.c / b.c - 1)))
    else:
        doc["why"] = "first 5-minute close above %.2f: %.2f at %s" % (level, b.c, doc["trigger_time"])
    return doc


def check_once(a, cfg, now=None):
    sym = n.normalize_symbol(a.symbol)
    n.lookup(sym)
    now = now or n.parse_now(a.now if a.now and ":" in a.now and len(a.now) > 5 else None)
    d = n.parse_date(a.date) or now.date()
    if a.date and a.now and len(a.now) <= 5:
        now = datetime.datetime.combine(d, n.parse_hhmm(a.now, "--now"))
    elif a.date and not a.now and d != now.date():
        now = datetime.datetime.combine(d, n.session(d)[1] if n.session(d) else n.CONT_END_NEW)
    if n.session(d) is None:
        raise n.NSEError("NSE is closed on %s (%s)" % (n.day_label(d), n.closed_reason(d) or "special"))
    bars = n.closed_bars(n.continuous(n.history(sym, d, d)), now)
    return evaluate(sym, bars, d, now, parse_setup(a.setup), a.minutes, cfg)


def report(doc):
    s = doc["status"].upper()
    print("%s  %s %s, %s" % (s, doc["symbol"], doc["date"], "opening-range breakout (%d min)" % doc["or_minutes"]
                             if doc["setup"] == "orb" else "level %.2f" % doc["level"]))
    if "or_high" in doc:
        print("  Opening range  %.2f to %.2f (mid %.2f)" % (doc["or_low"], doc["or_high"], doc["or_mid"]))
    if "last" in doc:
        print("  Last close     %.2f (bar ending %s)" % (doc["last"], doc["last_bar_end"]))
    if doc["status"] == "triggered":
        print("  Entry          %.2f at %s (%+.2f%% over the level)" % (doc["entry"], doc["trigger_time"], doc["over_pct"]))
    print("  " + doc["why"])
    print("  Entry window   %s to %s IST" % tuple(doc["entry_window"]))


def cmd_watch(a, cfg):
    if a.replay:
        d = n.parse_date(a.date)
        if not d:
            raise n.NSEError("--replay needs --date")
        s = n.session(d)
        t = datetime.datetime.combine(d, s[0]) + datetime.timedelta(minutes=n.BAR_MIN)
        last = None
        while t <= datetime.datetime.combine(d, s[1]):
            doc = check_once(a, cfg, now=t)
            if doc["status"] != last:
                print("%s  %s" % (n.clock(t), doc["status"].upper() + ": " + doc["why"]))
                last = doc["status"]
            if doc["status"] in ("triggered", "expired"):
                return doc
            t += datetime.timedelta(minutes=n.BAR_MIN)
        return doc
    deadline = time.time() + 60 * a.max_minutes
    last = None
    while True:
        now = n.now_ist()
        st, txt = n.market_status(now)
        if st == "closed" and now.time() >= n.CONT_END_NEW:
            raise n.NSEError("market closed: " + txt)
        doc = check_once(a, cfg, now=now)
        if doc["status"] != last or a.verbose:
            print("%s  %s" % (now.strftime("%H:%M:%S"), doc["status"].upper() + ": " + doc["why"]))
            sys.stdout.flush()
            last = doc["status"]
        if doc["status"] in ("triggered", "expired"):
            return doc
        if time.time() > deadline:
            print("stopped watching after %d minutes, still %s" % (a.max_minutes, doc["status"]))
            return doc
        time.sleep(max(10, a.every))


def main():
    p = argparse.ArgumentParser(description="NSE entry timer")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "watch"):
        q = sub.add_parser(name)
        q.add_argument("symbol")
        q.add_argument("--setup", default="orb")
        q.add_argument("--minutes", type=int, default=15, choices=(5, 15, 30))
        q.add_argument("--date")
        q.add_argument("--now", help='"HH:MM" with --date, or "YYYY-MM-DD HH:MM"')
        q.add_argument("--write", action="store_true")
        q.add_argument("--json", action="store_true")
        q.add_argument("--verbose", action="store_true")
        if name == "watch":
            q.add_argument("--every", type=int, default=30)
            q.add_argument("--max-minutes", type=int, default=300)
            q.add_argument("--replay", action="store_true")
    sub.add_parser("show")
    a = p.parse_args()
    if a.cmd == "show":
        doc = n.read_json(n.tpath("entry.json"))
        if not doc:
            raise n.NSEError("no trader/entry.json yet: run entry.py check SYMBOL --write")
        report(doc)
        return
    cfg = n.load_config()
    doc = check_once(a, cfg) if a.cmd == "check" else cmd_watch(a, cfg)
    if a.cmd == "watch" and not a.write:
        a.write = doc["status"] == "triggered"
    if a.write:
        n.write_json(n.tpath("entry.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1))
    else:
        if a.cmd == "check" or a.replay:
            report(doc)
        if a.write:
            print("wrote trader/entry.json")
        if doc["status"] == "triggered":
            print("Next: /nse-exit to set the stop and the target.")


if __name__ == "__main__":
    n.main_guard(main)
