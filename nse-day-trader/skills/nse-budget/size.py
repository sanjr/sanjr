#!/usr/bin/env python3
"""NSE Budget Manager: how many shares, so the loss at the stop (charges
included) stays inside your max loss per trade.

  size.py [--write]                       trader/plan.json + trader/config.json
  size.py --max-loss 500 --capital 100000 override the config for this run
  size.py --order-type MARKET             default LIMIT at the entry price
  size.py charges --buy 50000 --sell 50500 [--product CNC]   what a round trip costs

Writes trader/orders.json: one entry order with its stop and target.
"""

import argparse
import hashlib
import json
import os
import sys

_here = os.path.dirname(os.path.abspath(__file__))
for _lib in (os.path.join(_here, "..", "..", "lib"), os.path.join(_here, "..", "lib")):   # plugin layout, or ~/.claude/skills/lib
    if os.path.exists(os.path.join(_lib, "nsecore.py")):
        sys.path.insert(0, _lib)
        break
import nsecore as n  # noqa: E402


def size(plan, cfg, open_value=0.0):
    entry, stop, target = float(plan["entry"]), float(plan["stop"]), float(plan["target"])
    risk = entry - stop
    if risk <= 0 or target <= entry:
        raise n.NSEError("the plan needs stop < entry < target")
    max_loss = float(cfg["max_loss_per_trade"])
    cap, lev = float(cfg["capital"]), float(cfg["leverage"])
    if cfg["product"] == "CNC" and lev != 1:
        lev = 1.0
    buying_power = cap * lev - open_value
    pos_cap = cap * lev * float(cfg["max_position_pct"]) / 100.0
    value_cap = min(buying_power, pos_cap)
    # largest q with q*risk + charges(stop exit) <= max_loss and q*entry <= value_cap
    q = int(max_loss // risk)
    q = min(q, int(value_cap // entry))
    while q > 0 and q * risk + n.charges(q * entry, q * stop, cfg)["total"] > max_loss:
        q -= 1
    limits = {"max_loss": int(max_loss // risk), "position_cap": int(pos_cap // entry),
              "buying_power": int(max(buying_power, 0) // entry)}
    binding = min(limits, key=limits.get)
    if q <= 0:
        why = ("one share risks Rs %.2f plus charges, over your max loss Rs %.0f" % (risk, max_loss)) \
            if binding == "max_loss" or limits["max_loss"] < 1 else \
            ("one share costs Rs %.2f, over your %s" % (entry, "buying power" if binding == "buying_power" else "position cap"))
        raise n.NSEError("0 shares: " + why)
    c_stop = n.charges(q * entry, q * stop, cfg)
    c_tgt = n.charges(q * entry, q * target, cfg)
    loss = q * risk + c_stop["total"]
    win = q * (target - entry) - c_tgt["total"]
    be = n.charges(q * entry, q * entry, cfg)["total"] / q
    return {"qty": q, "value": round(q * entry, 2), "binding": binding if q == limits[binding] else "charges",
            "limits": limits, "loss_at_stop": round(loss, 2), "win_at_target": round(win, 2),
            "charges_at_stop": c_stop, "charges_at_target": c_tgt, "net_reward_risk": round(win / loss, 2),
            "breakeven_move": round(be, 2), "margin_needed": round(q * entry / lev, 2),
            "buying_power": round(buying_power, 2)}


def order_id(o):
    key = json.dumps({k: o[k] for k in ("symbol", "date", "qty", "price", "stop", "target", "order_type", "product")},
                     sort_keys=True)
    return hashlib.sha1(key.encode()).hexdigest()[:10]


def open_exposure():
    led = n.read_json(n.tpath(os.path.join("paper", "ledger.json")), {}) or {}
    return sum(p["qty"] * (p.get("fill") or p.get("limit") or 0) for p in led.get("positions", [])
               if p.get("status") in ("open", "pending"))


def build(a, cfg):
    plan = n.read_json(n.tpath("plan.json"))
    if not plan:
        raise n.NSEError("no trader/plan.json: run /nse-exit first")
    if a.max_loss:
        cfg["max_loss_per_trade"] = a.max_loss
    if a.capital:
        cfg["capital"] = a.capital
    s = size(plan, cfg, open_exposure())
    tick = plan.get("tick") or n.lookup(plan["symbol"])["tick"]
    o = {"symbol": plan["symbol"], "date": plan["date"], "side": "BUY", "qty": s["qty"],
         "order_type": a.order_type, "price": plan["entry"] if a.order_type == "LIMIT" else None,
         "product": cfg["product"], "exchange": "NSE", "stop": plan["stop"], "target": plan["target"],
         "flat_by": plan["flat_by"], "tick": tick, "entry_time": plan.get("entry_time"),
         "plan_entry": plan["entry"], "risk_per_share": plan["risk_per_share"]}
    if o["price"] is None:
        o["price_note"] = "MARKET: fills at whatever the price is; the max loss assumes the plan entry %.2f" % plan["entry"]
    o["id"] = order_id(o)
    o.update({k: s[k] for k in ("value", "loss_at_stop", "win_at_target", "net_reward_risk",
                                "breakeven_move", "margin_needed")})
    o["charges_at_stop"] = s["charges_at_stop"]["total"]
    o["charges_at_target"] = s["charges_at_target"]["total"]
    return {"orders": [o], "sizing": s, "config": {k: cfg[k] for k in (
        "capital", "max_loss_per_trade", "leverage", "max_position_pct", "product", "paper", "broker")},
        "made": n.now_ist().isoformat(sep=" ")}


def report(doc):
    o, s, c = doc["orders"][0], doc["sizing"], doc["config"]
    print("Position size: %s, %s" % (o["symbol"], o["date"]))
    print("  Account        %s capital, leverage %gx, %s, max loss a trade %s" % (
        n.inr(c["capital"], 0), c["leverage"], c["product"], n.inr(c["max_loss_per_trade"], 0)))
    print("  Risk a share   Rs %.2f (entry %.2f, stop %.2f)" % (o["risk_per_share"], o["plan_entry"], o["stop"]))
    lim = s["limits"]
    print("  Shares         %d  (max loss allows %d, position cap %d, buying power %d; charges trim the rest)" % (
        o["qty"], lim["max_loss"], lim["position_cap"], lim["buying_power"]))
    print("  Order value    %s   margin needed %s" % (n.inr(o["value"]), n.inr(o["margin_needed"])))
    print("  If the stop fills at %.2f:   lose %s  (incl. %s charges)" % (o["stop"], n.inr(o["loss_at_stop"]), n.inr(o["charges_at_stop"])))
    print("  If the target fills at %.2f: make %s  (after %s charges)" % (o["target"], n.inr(o["win_at_target"]), n.inr(o["charges_at_target"])))
    print("  Net reward:risk %.2f   break-even move Rs %.2f a share" % (o["net_reward_risk"], o["breakeven_move"]))
    print()
    print("  ORDER %s: BUY %d %s on NSE, %s %s, product %s" % (
        o["id"], o["qty"], o["symbol"], o["order_type"], ("at %.2f" % o["price"]) if o["price"] else "", o["product"]))
    print("    then a stop-loss SELL %d at %.2f (SL-M) and a target SELL %d at %.2f; flat by %s" % (
        o["qty"], o["stop"], o["qty"], o["target"], o["flat_by"]))
    cs = s["charges_at_stop"]
    print("  Charges at the stop: brokerage %.2f, STT %.0f, exchange %.2f, SEBI %.2f, stamp %.2f, GST %.2f" % (
        cs["brokerage"], cs["stt"], cs["exchange"], cs["sebi"], cs["stamp"], cs["gst"]))


def main():
    p = argparse.ArgumentParser(description="NSE budget manager")
    sub = p.add_subparsers(dest="cmd")
    c = sub.add_parser("charges")
    c.add_argument("--buy", type=float, required=True)
    c.add_argument("--sell", type=float, required=True)
    c.add_argument("--product", choices=("MIS", "CNC"))
    p.add_argument("--write", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--max-loss", type=float)
    p.add_argument("--capital", type=float)
    p.add_argument("--order-type", default="LIMIT", choices=("LIMIT", "MARKET"))
    a = p.parse_args()
    cfg = n.load_config()
    if a.cmd == "charges":
        ch = n.charges(a.buy, a.sell, cfg, a.product)
        print(json.dumps(ch, indent=1))
        print("net P&L: %s" % n.inr(a.sell - a.buy - ch["total"]))
        return
    doc = build(a, cfg)
    if a.write:
        n.write_json(n.tpath("orders.json"), doc)
    if a.json:
        print(json.dumps(doc, indent=1))
    else:
        report(doc)
        if a.write:
            print("wrote trader/orders.json")
        print("Next: /nse-risk to check it against your limits.")


if __name__ == "__main__":
    n.main_guard(main)
