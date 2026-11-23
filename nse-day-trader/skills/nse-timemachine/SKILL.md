---
name: nse-timemachine
description: >-
  NSE Time Machine. Before risking a rupee, replays the rest of the session
  10,000 times from the stock's own last 59 sessions of 5-minute bars (same
  time of day), and re-runs the same opening-range rule on each of those real
  days. Gives target-first, stop-first and neither odds, the record of the
  rule, and a plain verdict (coin flip / leans / strongly). Use when the user
  says "what are the odds", "replay it", "time machine", "will it hit the
  target", "chance kiti", "backtest this trade", or after nse-exit.
argument-hint: "run [--write] [--until HH:MM] [--replays N]"
---

# nse-timemachine

```bash
python3 "${CLAUDE_SKILL_DIR}/timemachine.py" run --write          # trader/plan.json, 10,000 replays, seed 19
python3 "${CLAUDE_SKILL_DIR}/timemachine.py" run --until 14:30
python3 "${CLAUDE_SKILL_DIR}/timemachine.py" run --symbol TCS --date 2026-11-23 --entry 2443.6 --stop 2419.6 --target 2491.6 --entry-time 09:45
python3 "${CLAUDE_SKILL_DIR}/timemachine.py" show
```

How: each simulated 5-minute bar is drawn from the same time slot (plus or
minus 2) of a past session, scaled to the running price. A bar touching both
stop and target counts as the stop. Fixed seed, so anyone can repeat it.
Needs at least 20 complete past sessions (thin stocks are refused).

## Steps

1. Run it on the plan. Report: target first %, stop first %, neither %,
   the history line (fired N of 59 days: X target, Y stop, Z neither), and the verdict.
2. If it leans to the stop, say so plainly. The user decides; never talk
   them into or out of a trade.
3. Next: `/nse-budget`.

## Rules

- A simulation from 60 days of the stock's own bars, not a prediction.
  Results, news, a circuit or a halt can do what those days never did.
- Average R is before charges.
