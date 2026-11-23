#!/usr/bin/env python3
"""NSE Order Executor: the ticket, and a paper-trading account that fills on real prices.

  ticket.py show                          every order: READY (risk PASS) or NOT READY, in plain words
  ticket.py paper ORDER_ID --yes          fill it in the paper account at the live price
  ticket.py update                        walk open paper positions: stop, target or flat-by hit?
  ticket.py status                        paper positions and today's P&L
  ticket.py close POSITION_ID --yes       close a paper position at the live price
  ticket.py kite ORDER_ID                 the exact arguments for a Zerodha Kite MCP place_order call
  ticket.py reset --yes                   wipe the paper ledger

Add --now "YYYY-MM-DD HH:MM" to practise on a past session.

This script never talks to a broker. For a real order, Claude shows you the
ticket, you type yes for that exact order, and Claude calls your broker's
connector with the arguments from `kite`. Paper trading is the default.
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

RISK_FRESH_MIN = 10       # a PASS older than this (in minutes) must be re-checked


def ledger_path():
    d = os.path.join(n.trader_dir(), "paper")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "ledger.json")


def load_ledger():
    return n.read_json(ledger_path(), {"positions": [], "log": []}) or {"positions": [], "log": []}


def save_ledger(led):
    n.write_json(ledger_path(), led)


def orders():
    doc = n.read_json(n.tpath("orders.json"))
    if not doc or not doc.get("orders"):
        raise n.NSEError("no trader/orders.json: run /nse-budget --write first")
    return doc["orders"]


def find_order(oid):
    for o in orders():
        if o["id"] == oid:
            return o
    raise n.NSEError("no order %s in trader/orders.json" % oid)


def risk_result(oid):
    doc = n.read_json(n.tpath("risk.json"), {}) or {}
    for r in doc.get("results", []):
        if r["id"] == oid:
            return r
    return None


def readiness(o, now):
    r = risk_result(o["id"])
    if r is None:
        return False, "not checked: run /nse-risk"
    if r["verdict"] != "PASS":
        bad = [c["check"] for c in r["checks"] if c["hard"] and not c["ok"]]
        return False, "risk BLOCKED it (%s)" % ", ".join(bad)
    at = datetime.datetime.fromisoformat(r["checked_at"])
    age = (now - at).total_seconds() / 60
    if age > RISK_FRESH_MIN or age < -1:
        return False, "the risk PASS is from %s, %d minutes ago: run /nse-risk again" % (at.strftime("%H:%M"), age)
    return True, "risk PASS at %s" % at.strftime("%H:%M")


def plain(o):
    px = ("a LIMIT order at Rs %.2f" % o["price"]) if o.get("price") else "a MARKET order"
    return ("BUY %d shares of %s on NSE, %s, product %s (%s). Value %s. "
            "Then a stop-loss SELL %d at Rs %.2f and a target SELL %d at Rs %.2f. Out by %s either way. "
            "Loss at the stop about %s, gain at the target about %s, charges included." % (
                o["qty"], o["symbol"], px, o["product"], "intraday" if o["product"] == "MIS" else "delivery",
                n.inr(o["value"]), o["qty"], o["stop"], o["qty"], o["target"], o["flat_by"],
                n.inr(o["loss_at_stop"]), n.inr(o["win_at_target"])))


def cmd_show(a, cfg, now):
    for o in orders():
        ok, why = readiness(o, now)
        print("ORDER %s  %s  (%s)" % (o["id"], "READY" if ok else "NOT READY", why))
        print("  " + plain(o))
        print("  Account: %s" % ("PAPER (no real money)" if cfg["paper"] else "LIVE via %s" % cfg["broker"]))
        print()
    print("To fill on paper: ticket.py paper ORDER_ID --yes (only after the user types yes for this exact order).")


def fill_price(o, now):
    """(price, time) for an immediate fill, or (None, time) when a LIMIT order must wait."""
    px, at = n.last_price(o["symbol"], now)
    tick = o.get("tick") or 0.05
    if o.get("price"):
        if px > o["price"]:
            return None, at
        return px, at
    return n.round_tick(px + tick, tick, "up"), at     # market: one tick of slippage


def cmd_paper(a, cfg, now):
    if not a.yes:
        raise n.NSEError("paper fills need --yes, given only after the user said yes to this exact order")
    o = find_order(a.id)
    ok, why = readiness(o, now)
    if not ok:
        raise n.NSEError("order %s is NOT READY: %s" % (o["id"], why))
    led = load_ledger()
    if any(p.get("order_id") == o["id"] for p in led["positions"]):
        raise n.NSEError("order %s was already filled on paper" % o["id"])
    px, at = fill_price(o, now)
    if px is not None and px <= o["stop"]:
        raise n.NSEError("not filled: price %.2f is already at or under the stop %.2f" % (px, o["stop"]))
    pid = "P%03d" % (len(led["positions"]) + 1)
    pos = {"id": pid, "order_id": o["id"], "symbol": o["symbol"], "date": o["date"], "qty": o["qty"],
           "limit": o.get("price"), "placed": now.strftime("%Y-%m-%d %H:%M"),
           "stop": o["stop"], "target": o["target"], "flat_by": o["flat_by"], "product": o["product"],
           "cancel_by": cfg["entry_window"][1]}
    if px is None:
        pos["status"] = "pending"
        led["positions"].append(pos)
        led["log"].append({"at": now.isoformat(sep=" "), "event": "placed", "position": pid, "limit": o["price"]})
        save_ledger(led)
        print("PAPER ORDER %s placed: BUY %d %s LIMIT %.2f. The last price is %.2f (%s), above the limit, so it "
              "waits. It fills if the price comes back to %.2f by %s, else it is cancelled. ticket.py update follows it." % (
                  pid, o["qty"], o["symbol"], o["price"], n.last_price(o["symbol"], now)[0], n.clock(at),
                  o["price"], pos["cancel_by"]))
        return
    pos.update(status="open", fill=px, fill_time=at.strftime("%Y-%m-%d %H:%M"))
    led["positions"].append(pos)
    led["log"].append({"at": now.isoformat(sep=" "), "event": "fill", "position": pid, "price": px})
    save_ledger(led)
    print("PAPER FILL %s: bought %d %s at Rs %.2f (%s). Stop %.2f, target %.2f, flat by %s." % (
        pid, o["qty"], o["symbol"], px, n.clock(at), o["stop"], o["target"], o["flat_by"]))
    print("Run ticket.py update (or /nse-alerts) to follow it.")


def try_fill_pending(p, now):
    """A pending LIMIT buy: did a 1-minute bar after it was placed trade at or under the limit?"""
    d = n.parse_date(p["date"])
    placed = datetime.datetime.strptime(p["placed"], "%Y-%m-%d %H:%M")
    cancel = datetime.datetime.combine(d, n.parse_hhmm(p["cancel_by"]))
    end = min(now, cancel)
    for b in n.closed_bars(n.history(p["symbol"], d, d, minutes=1), end):
        if b.t < placed or b.v <= 0:
            continue
        if b.l <= p["limit"]:
            px = min(p["limit"], b.o)
            if px <= p["stop"]:
                return "cancelled", "the price gapped through the stop before the limit filled"
            p.update(status="open", fill=px, fill_time=b.t.strftime("%Y-%m-%d %H:%M"))
            return "filled", "filled at %.2f in the %s minute" % (px, n.clock(b.t))
    if now >= cancel or now.date() > d:
        return "cancelled", "the price never came back to %.2f by %s" % (p["limit"], n.clock(cancel))
    return "pending", "still waiting for %.2f" % p["limit"]


def walk(p, now):
    """Return (exit_price, exit_time, reason) if stop/target/flat-by hit by `now`, else None."""
    d = n.parse_date(p["date"])
    start = datetime.datetime.strptime(p["fill_time"], "%Y-%m-%d %H:%M")
    flat = datetime.datetime.combine(d, n.parse_hhmm(p["flat_by"]))
    end = min(now, datetime.datetime.combine(d, n.session(d)[1]))
    bars = [b for b in n.closed_bars(n.history(p["symbol"], d, d, minutes=1), end) if b.t >= start and b.v > 0]
    for b in bars:
        if n.bar_end(b) > flat:
            break
        if b.l <= p["stop"]:
            return min(p["stop"], b.o), n.bar_end(b), "stop"
        if b.h >= p["target"]:
            return max(p["target"], b.o), n.bar_end(b), "target"
    if now >= flat or now.date() > d:
        last = [b for b in bars if n.bar_end(b) <= flat]
        if last:
            return last[-1].c, n.bar_end(last[-1]), "flat-by"
        px, at = n.last_price(p["symbol"], flat)
        return px, at, "flat-by"
    return None


def close_pos(p, px, at, reason, cfg, led):
    gross = (px - p["fill"]) * p["qty"]
    ch = n.charges(p["fill"] * p["qty"], px * p["qty"], cfg, p.get("product"))
    p.update(status="closed", exit=round(px, 2), exit_time=at.strftime("%Y-%m-%d %H:%M"), exit_reason=reason,
             gross_pnl=round(gross, 2), charges=ch["total"], net_pnl=round(gross - ch["total"], 2))
    led["log"].append({"at": n.now_ist().isoformat(sep=" "), "event": "exit", "position": p["id"],
                       "price": px, "reason": reason})


def cmd_update(a, cfg, now):
    led = load_ledger()
    for p in [x for x in led["positions"] if x["status"] == "pending"]:
        st, why = try_fill_pending(p, now)
        if st == "cancelled":
            p["status"] = "cancelled"
            p["cancel_reason"] = why
        led["log"].append({"at": n.now_ist().isoformat(sep=" "), "event": st, "position": p["id"]})
        print("%s %s: limit order %s (%s)" % (p["id"], p["symbol"], st.upper(), why))
    opened = [p for p in led["positions"] if p["status"] == "open"]
    if not opened:
        save_ledger(led)
        print("no open paper positions")
        return
    for p in opened:
        hit = walk(p, now)
        if hit:
            close_pos(p, hit[0], hit[1], hit[2], cfg, led)
            print("%s %s: %s hit at %s, sold %d at Rs %.2f. Net P&L %s (charges %s)" % (
                p["id"], p["symbol"], hit[2].upper(), n.clock(hit[1]), p["qty"], p["exit"],
                n.inr(p["net_pnl"]), n.inr(p["charges"])))
        else:
            px, at = n.last_price(p["symbol"], now)
            print("%s %s: open, last Rs %.2f (%s), unrealized %s before charges. Stop %.2f, target %.2f" % (
                p["id"], p["symbol"], px, n.clock(at), n.inr((px - p["fill"]) * p["qty"]), p["stop"], p["target"]))
    save_ledger(led)


def cmd_status(a, cfg, now):
    led = load_ledger()
    if not led["positions"]:
        print("paper account: no trades yet. Capital %s" % n.inr(cfg["capital"], 0))
        return
    print("%-5s %-11s %-10s %5s %9s %9s %-8s %11s" % ("id", "date", "symbol", "qty", "in", "out", "how", "net P&L"))
    for p in led["positions"]:
        how = p.get("exit_reason") or p["status"]
        print("%-5s %-11s %-10s %5d %9s %9s %-9s %11s" % (
            p["id"], p["date"], p["symbol"], p["qty"], ("%.2f" % p["fill"]) if p.get("fill") else "-",
            ("%.2f" % p["exit"]) if p.get("exit") else "-", how,
            n.inr(p["net_pnl"]) if "net_pnl" in p else "-"))
    closed = [p for p in led["positions"] if p["status"] == "closed"]
    tot = sum(p["net_pnl"] for p in closed)
    today = sum(p["net_pnl"] for p in closed if p["date"] == now.date().isoformat())
    wins = sum(1 for p in closed if p["net_pnl"] > 0)
    print()
    print("closed %d (won %d), net %s, charges paid %s. Today: %s" % (
        len(closed), wins, n.inr(tot), n.inr(sum(p["charges"] for p in closed)), n.inr(today)))


def cmd_close(a, cfg, now):
    if not a.yes:
        raise n.NSEError("closing needs --yes, after the user said so")
    led = load_ledger()
    p = next((x for x in led["positions"] if x["id"] == a.id and x["status"] == "open"), None)
    if not p:
        raise n.NSEError("no open paper position %s" % a.id)
    px, at = n.last_price(p["symbol"], now)
    close_pos(p, px, at, "manual", cfg, led)
    save_ledger(led)
    print("%s closed at Rs %.2f: net %s" % (p["id"], px, n.inr(p["net_pnl"])))


def cmd_kite(a, cfg, now):
    o = find_order(a.id)
    ok, why = readiness(o, now)
    entry = {"variety": "regular", "exchange": "NSE", "tradingsymbol": o["symbol"], "transaction_type": "BUY",
             "quantity": o["qty"], "product": o["product"], "order_type": "LIMIT" if o.get("price") else "MARKET",
             "validity": "DAY", "tag": "nsedt" + o["id"][:5]}
    if o.get("price"):
        entry["price"] = o["price"]
    stop = {"variety": "regular", "exchange": "NSE", "tradingsymbol": o["symbol"], "transaction_type": "SELL",
            "quantity": o["qty"], "product": o["product"], "order_type": "SL-M", "trigger_price": o["stop"],
            "validity": "DAY", "tag": "nsedt" + o["id"][:5]}
    print("ORDER %s  %s  (%s)" % (o["id"], "READY" if ok else "NOT READY", why))
    print(plain(o))
    print()
    print("1) entry, Kite MCP place_order arguments:")
    print(json.dumps(entry, indent=1))
    print("2) after the entry fills, the protective stop:")
    print(json.dumps(stop, indent=1))
    print("3) the target (Rs %.2f) and the %s exit: Kite has no OCO for MIS. Use /nse-alerts to ring at the target and "
          "at %s; then cancel the stop and sell, or let the broker's auto square-off close it." % (
              o["target"], o["flat_by"], o["flat_by"]))
    if cfg["paper"]:
        print()
        print('Config says "paper": true. Real orders stay off until the user sets "paper": false in trader/config.json.')


def main():
    p = argparse.ArgumentParser(description="NSE order executor (paper by default)")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--now", help='"YYYY-MM-DD HH:MM" India time, to practise on a past session')
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show", parents=[common])
    q = sub.add_parser("paper", parents=[common])
    q.add_argument("id")
    q.add_argument("--yes", action="store_true")
    sub.add_parser("update", parents=[common])
    sub.add_parser("status", parents=[common])
    q = sub.add_parser("close", parents=[common])
    q.add_argument("id")
    q.add_argument("--yes", action="store_true")
    q = sub.add_parser("kite", parents=[common])
    q.add_argument("id")
    q = sub.add_parser("reset", parents=[common])
    q.add_argument("--yes", action="store_true")
    a = p.parse_args()
    cfg = n.load_config()
    now = n.parse_now(a.now)
    if a.cmd == "reset":
        if not a.yes:
            raise n.NSEError("reset needs --yes")
        save_ledger({"positions": [], "log": []})
        print("paper ledger wiped")
        return
    {"show": cmd_show, "paper": cmd_paper, "update": cmd_update, "status": cmd_status,
     "close": cmd_close, "kite": cmd_kite}[a.cmd](a, cfg, now)


if __name__ == "__main__":
    n.main_guard(main)
