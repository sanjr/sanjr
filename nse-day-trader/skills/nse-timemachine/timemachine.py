#!/usr/bin/env python3
"""NSE Time Machine: replay the rest of the session 10,000 times before you risk a rupee.

  timemachine.py run [--write] [--replays 10000] [--seed 19] [--sessions 59]
  timemachine.py run --symbol TCS --date 2026-11-23 --entry 2443.6 --stop 2419.6 --target 2491.6 --entry-time 09:45
  timemachine.py show

How it works
  1. The stock's own last N full sessions of 5-minute bars (9:15 to 3:15 PM,
     72 bars each) form a pool: for every bar slot, each past day's bar as
     open/high/low/close relative to the previous bar's close.
  2. Monte Carlo: from the entry bar to the flat-by bar, draw each bar from the
     pool at that time of day (plus or minus 2 slots), scale it to the running
     price, and see whether the stop or the target is touched first. A bar that
     touches both counts as the stop (conservative). 10,000 replays, fixed seed.
  3. History: the same rule (opening-range breakout, same stop rule, same R
     target) run on each of those real past sessions.

A simulation from 60 days of the stock's own bars, not a prediction. Results,
news, a circuit or a halt can do things those days never did.
"""

import argparse
import datetime
import json
import os
import random
import statistics
import sys

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402

SB = n.SESSION_BARS
SAMPLE_Q = (0.05, 0.25, 0.5, 0.75, 0.95)
COIN_FLIP, STRONG, MANY_NEITHER = 0.05, 0.15, 0.40


def full_sessions(bars, before, want):
    """The last `want` complete sessions before `before`: {date: [72 bars]}."""
    days = n.split_days(n.continuous(bars))
    out = []
    for d in sorted(days):
        if d >= before:
            continue
        D = days[d][:SB]
        if len(D) != SB or D[0].t.time() != n.OPEN:
            continue
        if any(D[i].t != D[0].t + datetime.timedelta(minutes=n.BAR_MIN * i) for i in range(SB)):
            continue
        out.append((d, D))
    return out[-want:]


def build_pool(sessions):
    pool = [[] for _ in range(SB)]
    for _, D in sessions:
        for i in range(1, SB):
            pc = D[i - 1].c
            pool[i].append((D[i].o / pc, D[i].h / pc, D[i].l / pc, D[i].c / pc))
    return pool


def pct(a, q):
    return a[min(len(a) - 1, int(q * len(a)))]


def simulate(pool, entry, stop, target, k, last, replays=10000, seed=19, window=2):
    risk = entry - stop
    r_target = round((target - entry) / risk, 4)
    rng = random.Random(seed)
    choice, randint = rng.choice, rng.randint

    def slot(i):
        return i if window == 0 else min(SB - 1, max(1, i + randint(-window, window)))

    outcomes, closes = [], []
    cols = [[] for _ in range(last - k + 1)]
    for r in range(replays):
        p, oc = entry, None
        if r < 2000:
            cols[0].append(p)
        for j, i in enumerate(range(k + 1, last + 1)):
            o, h, l, c = choice(pool[slot(i)])
            if oc is None:
                if p * l <= stop:
                    oc = "stop"
                elif p * h >= target:
                    oc = "target"
            p = p * c
            if r < 2000:
                cols[j + 1].append(p)
        outcomes.append(oc or "close")
        closes.append(p)
    cnt = {x: outcomes.count(x) for x in ("target", "stop", "close")}
    Rs = [r_target if o == "target" else -1.0 if o == "stop" else (p - entry) / risk for o, p in zip(outcomes, closes)]
    green = sum(1 for o, p in zip(outcomes, closes) if o == "target" or (o == "close" and p > entry))
    srt = sorted(closes)
    bands = [[round(pct(sorted(c), q), 2) for q in SAMPLE_Q] for c in cols]
    return {"replays": replays, "seed": seed, "window": window, "bars_left": last - k,
            "p_target": round(cnt["target"] / replays, 4), "p_stop": round(cnt["stop"] / replays, 4),
            "p_neither": round(cnt["close"] / replays, 4), "p_green": round(green / replays, 4),
            "median_close": round(pct(srt, 0.5), 2), "p5_close": round(pct(srt, 0.05), 2),
            "p95_close": round(pct(srt, 0.95), 2), "avg_R": round(statistics.mean(Rs), 3),
            "r_at_target": r_target, "bands": bands}


def rule_stop(rule, oh, ol, entry, tick):
    if rule["stop"] == "or-mid":
        return n.round_tick((oh + ol) / 2, tick, "down")
    if rule["stop"] == "or-low":
        return n.round_tick(ol, tick, "down")
    return n.round_tick(entry * (1 - rule["stop_pct"] / 100.0), tick, "down")


def history_replay(sessions, rule, last, tick, window_end):
    """The plan's rule on each real past session."""
    nb = rule["or_minutes"] // n.BAR_MIN
    trades = []
    for d, D in sessions:
        oh = max(b.h for b in D[:nb])
        ol = min(b.l for b in D[:nb])
        kk = None
        for i in range(nb, min(last, window_end) + 1):
            if D[i].c < ol:
                break          # broke down first: no long that day
            if D[i].c > oh:
                kk = i
                break
        if kk is None:
            continue
        e = D[kk].c
        s = rule_stop(rule, oh, ol, e, tick)
        risk = e - s
        if risk <= 0:
            continue
        t = n.round_tick(e + rule["target_r"] * risk, tick, "up")
        oc = None
        for b in D[kk + 1:last + 1]:
            if b.l <= s:
                oc = "stop"
                break
            if b.h >= t:
                oc = "target"
                break
        cl = D[last].c
        R = (t - e) / risk if oc == "target" else -1.0 if oc == "stop" else (cl - e) / risk
        trades.append({"date": d.isoformat(), "time": n.clock(n.bar_end(D[kk])), "entry": e, "stop": s,
                       "target": t, "outcome": oc or "close", "R": round(R, 2)})
    return {"sessions": len(sessions), "triggered": len(trades),
            "target": sum(1 for x in trades if x["outcome"] == "target"),
            "stop": sum(1 for x in trades if x["outcome"] == "stop"),
            "close": sum(1 for x in trades if x["outcome"] == "close"),
            "green": sum(1 for x in trades if x["R"] > 0),
            "avg_R": round(statistics.mean(x["R"] for x in trades), 3) if trades else None,
            "rule": rule, "trades": trades}


def lean(mc):
    pt, ps = mc["p_target"], mc["p_stop"]
    if pt + ps <= 0:
        return None
    r = mc["r_at_target"] or 1.0
    share, even = pt / (pt + ps), 1.0 / (1.0 + r)
    return share - even, share, even


def verdict(mc):
    lv = lean(mc)
    if lv is None:
        return "No replay reached the target or the stop by the flat-by time: the price then decides every one."
    d, share, even = lv
    r = mc["r_at_target"]
    one = abs(r - 1) < 0.01
    if abs(d) < COIN_FLIP:
        head = "Close to a coin flip" if one else "Close to break-even"
    elif abs(d) < STRONG:
        head = "Leans toward the target" if d > 0 else "Leans toward the stop"
    else:
        head = "Strongly toward the target" if d > 0 else "Strongly toward the stop"
    odds = "target first %.1f%% vs stop first %.1f%%" % (100 * mc["p_target"], 100 * mc["p_stop"])
    if one:
        return "%s: %s." % (head, odds)
    return ("%s: at %gR the target must come first in %.0f%% of the replays that hit a side to break even; "
            "it did in %.0f%% (%s)." % (head, round(r, 2), 100 * even, 100 * share, odds))


def load_plan(a):
    if a.symbol:
        need = [("entry", a.entry), ("stop", a.stop), ("target", a.target), ("date", a.date)]
        miss = [k for k, v in need if v is None]
        if miss:
            raise n.NSEError("with --symbol, also give " + ", ".join("--" + m for m in miss))
        p = {"symbol": n.normalize_symbol(a.symbol), "date": a.date, "entry": a.entry, "stop": a.stop,
             "target": a.target, "entry_time": a.entry_time, "flat_by": a.until or n.load_config()["flat_by"],
             "or_minutes": 15, "stop_rule": a.stop_rule or "price", "setup": "orb", "or_high": a.or_high, "or_low": a.or_low}
    else:
        p = n.read_json(n.tpath("plan.json"))
        if not p:
            raise n.NSEError("no trader/plan.json: run /nse-exit first, or pass --symbol --date --entry --stop --target")
        if a.until:
            p["flat_by"] = a.until
    if p["stop"] >= p["entry"] or p["target"] <= p["entry"]:
        raise n.NSEError("a long plan needs stop < entry < target")
    return p


def entry_bar(p):
    if p.get("entry_bar") is not None:
        return int(p["entry_bar"])
    if not p.get("entry_time"):
        raise n.NSEError("the plan has no entry time: pass --entry-time HH:MM (the close of the entry bar)")
    s = str(p["entry_time"]).strip().upper()
    t = datetime.datetime.strptime(s.replace(" ", ""), "%I:%M%p").time() if s.endswith(("AM", "PM")) else n.parse_hhmm(s)
    return n.slot_of(t) - 1


def run(a):
    p = load_plan(a)
    sym, d = p["symbol"], n.parse_date(p["date"])
    info = n.lookup(sym)
    k = entry_bar(p)
    flat = n.parse_hhmm(p["flat_by"])
    last = min(SB - 1, n.slot_of(flat) - 1)
    if not 0 <= k < last:
        raise n.NSEError("the entry bar (%d) must come before the flat-by bar (%d)" % (k, last))
    start = d - datetime.timedelta(days=int(a.sessions * 1.6) + 10)
    bars = n.history(sym, start, d - datetime.timedelta(days=1))
    sessions = full_sessions(bars, d, a.sessions)
    if len(sessions) < 20:
        raise n.NSEError("only %d complete past sessions for %s (need 20): too illiquid or too new to replay" % (len(sessions), sym))
    pool = build_pool(sessions)
    mc = simulate(pool, p["entry"], p["stop"], p["target"], k, last, a.replays, a.seed, a.window)
    hist = None
    rule_txt = None
    if p.get("setup") == "orb":
        sr = (p.get("stop_rule") or "or-mid").lower()
        rule = {"or_minutes": int(p.get("or_minutes") or 15), "target_r": round((p["target"] - p["entry"]) / (p["entry"] - p["stop"]), 2)}
        if sr in ("or-mid", "or-low"):
            rule["stop"] = sr
        else:
            rule["stop"], rule["stop_pct"] = "pct", round(100 * (p["entry"] - p["stop"]) / p["entry"], 3)
        cfg = n.load_config()
        wend = n.slot_of(n.parse_hhmm(cfg["entry_window"][1])) - 1
        hist = history_replay(sessions, rule, last, info["tick"], wend)
        rule_txt = rule
    return {"symbol": sym, "date": p["date"], "entry": p["entry"], "stop": p["stop"], "target": p["target"],
            "entry_bar": k, "entry_time": n.clock(n.bar_end(datetime.datetime.combine(d, n.slot_time(k)))),
            "flat_by": flat.strftime("%H:%M"), "sessions_used": [sessions[0][0].isoformat(), sessions[-1][0].isoformat(), len(sessions)],
            "monte_carlo": mc, "history": hist, "verdict": verdict(mc), "rule": rule_txt,
            "made": n.now_ist().isoformat(sep=" ")}


def report(doc):
    mc = doc["monte_carlo"]
    print("Time Machine: %s %s, long at Rs %.2f (%s), stop %.2f, target %.2f, flat by %s" % (
        doc["symbol"], doc["date"], doc["entry"], doc["entry_time"], doc["stop"], doc["target"],
        n.clock(n.parse_hhmm(doc["flat_by"]))))
    a, b, c = doc["sessions_used"]
    print("  Pool: %d past sessions of 5-minute bars, %s to %s. %d replays, seed %d, +/-%d slots." % (
        c, a, b, mc["replays"], mc["seed"], mc["window"]))
    print()
    print("  Monte Carlo (%d bars to go)" % mc["bars_left"])
    print("    target first        %5.1f%%" % (100 * mc["p_target"]))
    print("    stop first          %5.1f%%" % (100 * mc["p_stop"]))
    print("    neither by flat-by  %5.1f%%" % (100 * mc["p_neither"]))
    print("    finished green      %5.1f%%   average R %+.3f (before charges)" % (100 * mc["p_green"], mc["avg_R"]))
    print("    price at flat-by    5%%: %.2f   median: %.2f   95%%: %.2f" % (mc["p5_close"], mc["median_close"], mc["p95_close"]))
    h = doc.get("history")
    if h:
        print()
        r = h["rule"]
        print("  History: the same rule (%d-min range, stop %s, target %gR) on each real session" % (
            r["or_minutes"], r["stop"] if r["stop"] != "pct" else "%.2f%%" % r["stop_pct"], r["target_r"]))
        if h["triggered"]:
            print("    fired %d of %d days: %d target, %d stop, %d neither. Green %d. Average R %+.3f" % (
                h["triggered"], h["sessions"], h["target"], h["stop"], h["close"], h["green"], h["avg_R"]))
            for t in h["trades"][-5:]:
                print("      %s %-8s in %.2f -> %-6s %+.2f R" % (t["date"], t["time"], t["entry"], t["outcome"], t["R"]))
        else:
            print("    it never fired in those %d sessions" % h["sessions"])
    print()
    print("  Verdict: " + doc["verdict"])
    if mc["p_neither"] > MANY_NEITHER:
        print("  %.0f%% of replays hit neither: the flat-by exit decides those." % (100 * mc["p_neither"]))
    print("  A simulation from the stock's own recent bars, not a prediction.")


def main():
    p = argparse.ArgumentParser(description="NSE time machine")
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("run")
    q.add_argument("--write", action="store_true")
    q.add_argument("--json", action="store_true")
    q.add_argument("--replays", type=int, default=10000)
    q.add_argument("--seed", type=int, default=19)
    q.add_argument("--window", type=int, default=2)
    q.add_argument("--sessions", type=int, default=59)
    q.add_argument("--until", help="flat-by time HH:MM")
    q.add_argument("--symbol")
    q.add_argument("--date")
    q.add_argument("--entry", type=float)
    q.add_argument("--stop", type=float)
    q.add_argument("--target", type=float)
    q.add_argument("--entry-time")
    q.add_argument("--stop-rule")
    q.add_argument("--or-high", type=float)
    q.add_argument("--or-low", type=float)
    sub.add_parser("show")
    a = p.parse_args()
    if a.cmd == "show":
        doc = n.read_json(n.tpath("timemachine.json"))
        if not doc:
            raise n.NSEError("no trader/timemachine.json yet: run timemachine.py run --write")
        report(doc)
        return
    if not 100 <= a.replays <= 200000:
        raise n.NSEError("--replays between 100 and 200000")
    doc = run(a)
    if a.write:
        n.write_json(n.tpath("timemachine.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1))
    else:
        report(doc)
        if a.write:
            print("wrote trader/timemachine.json")
        print("Next: /nse-budget to size it.")


if __name__ == "__main__":
    n.main_guard(main)
