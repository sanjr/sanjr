---
name: nse-risk
description: >-
  NSE Risk Manager. PASS or BLOCK for each order in trader/orders.json against
  the user's limits: max loss a trade (charges in), daily loss limit, trades a
  day, open positions, no doubling up, net reward:risk, position size, buying
  power, entry window, time to flat-by, price still above the stop, not
  chasing (over 0.5R past the entry), series (no MIS on BE/T2T), upper
  circuit from NSE's price-band list, liquidity. Writes trader/risk.json;
  nse-broker only fills an order whose exact id passed in the last 10
  minutes. Use when the user says "check my risk", "is this safe", "risk
  check", "PASS or BLOCK", or after nse-budget.
argument-hint: "[--now 'YYYY-MM-DD HH:MM'] [--json]"
---

# nse-risk

```bash
python3 "${CLAUDE_SKILL_DIR}/check.py"
python3 "${CLAUDE_SKILL_DIR}/check.py" --now "2026-11-23 09:50"     # replay / practice
python3 "${CLAUDE_SKILL_DIR}/check.py" --offline                    # skip live price checks
```

`FAIL` lines block. `warn` lines (circuit distance, liquidity) do not, but
read them out. Today's trades and P&L come from the paper ledger
(trader/paper/ledger.json).

## Steps

1. Run it. Say PASS or BLOCK first, then each FAIL with its reason.
2. On BLOCK, the fix is a new plan (nse-exit) or waiting, never a looser limit.
   Do not edit trader/config.json to get a PASS unless the user explicitly
   asks to change that limit for good, and say what it changes.
3. On PASS: `/nse-broker` to show the ticket.
