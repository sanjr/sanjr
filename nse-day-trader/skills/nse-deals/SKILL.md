---
name: nse-deals
description: >-
  NSE Bulk & Block Deals tracker. Reads NSE's public bulk-deal (over 0.5% of
  a company's shares) and block-deal files for the latest session: who bought
  and sold, how many shares, at what price, in crore; filters by stock,
  client name (e.g. a fund), side and size; nets buy vs sell per stock. Use
  when the user says "bulk deals", "block deals", "who bought", "FII/fund
  buying in X", "big investor trades", "mothe deals", "smart money".
argument-hint: "[--symbol X] [--client NAME] [--side BUY|SELL] [--min-cr N] [--summary]"
---

# nse-deals

```bash
python3 "${CLAUDE_SKILL_DIR}/deals_cli.py"                       # all deals, biggest first
python3 "${CLAUDE_SKILL_DIR}/deals_cli.py" --summary             # net buy/sell per stock
python3 "${CLAUDE_SKILL_DIR}/deals_cli.py" --symbol LENSKART
python3 "${CLAUDE_SKILL_DIR}/deals_cli.py" --client "GOLDMAN" --side BUY
python3 "${CLAUDE_SKILL_DIR}/deals_cli.py" --min-cr 25 --watch-list nifty500
```

## Steps

1. Run it; show the biggest deals or the net summary as a table.
2. Explain what a matched buy and sell by the same client the same day
   usually is (an arbitrage or market-making trade, not a view).
3. Public data filed by the exchange after the session. Not a signal on its own.
