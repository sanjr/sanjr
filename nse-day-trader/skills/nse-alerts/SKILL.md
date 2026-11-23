---
name: nse-alerts
description: >-
  NSE Price Alerts. Rings once when an Indian stock trades at or above / at
  or below a price, when the plan's stop or target is touched, at the flat-by
  time, or at the 9:15 AM bell. Reads 1-minute bars, so a touch between two
  checks is not missed. Use when the user says "alert me", "tell me when TCS
  hits 2500", "set alerts for my trade", "alarm laav", "stop la alert",
  "remind me at 3 PM", or after a paper/real fill.
argument-hint: "add --from-plan | add SYMBOL above|below PRICE | add time HH:MM | check | watch"
---

# nse-alerts

```bash
python3 "${CLAUDE_SKILL_DIR}/alerts.py" add --from-plan                  # stop, target, flat-by
python3 "${CLAUDE_SKILL_DIR}/alerts.py" add RELIANCE above 1400 --note "breakout"
python3 "${CLAUDE_SKILL_DIR}/alerts.py" add time 15:00 --note "close everything"
python3 "${CLAUDE_SKILL_DIR}/alerts.py" add open
python3 "${CLAUDE_SKILL_DIR}/alerts.py" check
python3 "${CLAUDE_SKILL_DIR}/alerts.py" watch --every 60                 # until all rang or the close
python3 "${CLAUDE_SKILL_DIR}/alerts.py" list
python3 "${CLAUDE_SKILL_DIR}/alerts.py" clear [--all]
```

## Steps

1. After a fill: `add --from-plan`, then run `watch` in the background (or
   `check` on a `/loop 1m`). Also run `nse-broker update` when an alert rings
   so the paper position closes.
2. When an alert rings, tell the user right away, in one line, with the price
   and the time. For a stop: "the plan says get out".
3. Alerts tell; they never sell.
