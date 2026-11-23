---
name: nse-exit
description: >-
  NSE Exit Planner. Sets the stop-loss and the target BEFORE the entry, in
  rupees on the stock's NSE tick: stop at the opening-range midpoint by
  default (or range low, your price, a percent, or K x ATR), target at 2R by
  default, flat by 3:05 PM (MIS). Refuses a stop at or above the entry, a stop
  too tight (under 0.15%) and an entry after the flat-by time. Writes
  trader/plan.json. Use when the user says "set my stop", "stop loss kuthe",
  "target kay", "plan the exit", "risk reward", or right after nse-entry
  triggers.
argument-hint: "plan [--stop or-mid|or-low|price:X|pct:X|atr:K] [--target 2R|1.5R|price:X] [--write]"
---

# nse-exit

```bash
python3 "${CLAUDE_SKILL_DIR}/exit.py" plan --write                       # from trader/entry.json
python3 "${CLAUDE_SKILL_DIR}/exit.py" plan --stop or-low --target 1.5R --write
python3 "${CLAUDE_SKILL_DIR}/exit.py" plan --stop atr:1.5 --write
python3 "${CLAUDE_SKILL_DIR}/exit.py" plan --entry 2450 --write          # a late entry at the current price
python3 "${CLAUDE_SKILL_DIR}/exit.py" plan --symbol TCS --entry 2443.6 --or-high 2434.4 --or-low 2404.9 --date 2026-11-23 --entry-time 09:45
python3 "${CLAUDE_SKILL_DIR}/exit.py" show
```

- The stop rounds down to the tick (away from the entry); the target rounds up.
- Reward:risk here is before charges. nse-budget adds brokerage, STT,
  exchange charges, SEBI fee, stamp duty and GST.
- Flat by `flat_by` (config, default 15:05): brokers square off MIS around
  3:15-3:20 PM and continuous trading ends at 3:15 PM.

## Steps

1. Use the default stop for an ORB unless the user names one. A level setup
   needs a stop: ask.
2. `plan --write`, read back entry, stop and why, target, risk a share, R:R, flat by.
3. On a refusal, give the reason and the fix. Never loosen anything yourself.
4. Say once: a stop is a plan, not a guarantee (a gap or a circuit can fill past it).
5. Next: `/nse-timemachine`, then `/nse-budget`.

Never move a stop further from the entry once a trade is on.
