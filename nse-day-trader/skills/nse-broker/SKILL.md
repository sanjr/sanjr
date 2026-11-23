---
name: nse-broker
description: >-
  NSE Order Executor. Shows each order in plain words with READY / NOT READY
  (risk PASS within 10 minutes), fills it in a PAPER account on real NSE
  prices (limit orders wait for the price; stop, target and flat-by are
  walked minute by minute, with charges), and prints the exact Zerodha Kite
  MCP place_order arguments for a real order. Nothing is sent without the
  user typing yes for that exact order. Use when the user says "place the
  order", "buy it", "paper trade", "order taak", "kharedi kar", "my
  positions", "today's P&L", "close it", or after nse-risk passes.
argument-hint: "show | paper ORDER_ID --yes | update | status | close ID --yes | kite ORDER_ID"
---

# nse-broker

```bash
python3 "${CLAUDE_SKILL_DIR}/ticket.py" show
python3 "${CLAUDE_SKILL_DIR}/ticket.py" paper ORDER_ID --yes     # ONLY after the user typed yes to this order
python3 "${CLAUDE_SKILL_DIR}/ticket.py" update                   # pending fills, stop/target/flat-by exits
python3 "${CLAUDE_SKILL_DIR}/ticket.py" status
python3 "${CLAUDE_SKILL_DIR}/ticket.py" close P001 --yes
python3 "${CLAUDE_SKILL_DIR}/ticket.py" kite ORDER_ID            # arguments for a real Kite order
python3 "${CLAUDE_SKILL_DIR}/ticket.py" update --now "2026-11-23 15:30"   # practise on a past day
```

## The yes rule (never skip it)

1. Run `show`. Paste the plain-words line for the order to the user.
2. Ask: "Type yes to place this exact order (paper)". Anything but a clear
   yes for THAT order id means no.
3. Only then run `paper ORDER_ID --yes`. One yes covers one order.
4. Never pass `--yes` on your own, never reuse an earlier yes, never batch.

## Real orders (only when the user has set "paper": false)

The script never talks to a broker. For a real order:
1. The user must have a broker connector (Zerodha's Kite MCP, or their
   broker's own MCP) with order tools set to "Needs approval", never
   "Always allow".
2. Run `kite ORDER_ID`, show the ticket, get a typed yes for that order.
3. Call the connector's place_order with exactly those arguments, then the
   SL-M stop after the entry fills. Claude's Allow / Deny card is a second check.
4. Kite has no OCO for MIS: set `/nse-alerts` for the target and flat-by.

If `"paper": true` (the default), refuse real orders and say how to switch.
Never use margin, short selling, F&O or CNC unless the config says so.
