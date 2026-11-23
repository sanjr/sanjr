---
name: nse-entry
description: >-
  NSE Entry Timer. Watches one Indian stock bar by bar and says WAITING,
  TRIGGERED or EXPIRED for an opening-range breakout (first 5-minute close
  above the 9:15-9:30 high) or a level you name (a close above it, crossed
  from below). Expires a breakdown-first day, a failed breakout (closes back
  under the range midpoint) and anything after the entry window. Writes
  trader/entry.json for nse-exit. Use when the user says "when do I buy",
  "time my entry", "is RELIANCE triggered", "watch TCS", "kevha ghyaycha",
  "entry kadhi", or after /nse-scanner.
argument-hint: "check|watch SYMBOL [--setup orb|level:PRICE] [--write]"
---

# nse-entry

Long side only. A bar counts only once its 5 minutes are over. Reply in the
user's language.

```bash
python3 "${CLAUDE_SKILL_DIR}/entry.py" check TCS --write
python3 "${CLAUDE_SKILL_DIR}/entry.py" check RELIANCE --setup level:1385
python3 "${CLAUDE_SKILL_DIR}/entry.py" watch INFY --every 30          # polls until triggered/expired, writes on trigger
python3 "${CLAUDE_SKILL_DIR}/entry.py" check TCS --date 2026-11-23 --now 09:50   # replay
python3 "${CLAUDE_SKILL_DIR}/entry.py" watch TCS --date 2026-11-23 --replay      # step a past day
python3 "${CLAUDE_SKILL_DIR}/entry.py" show
```

## States

| state | meaning |
| --- | --- |
| WAITING | range still forming, or no close above the level yet, inside the window |
| TRIGGERED | the first close above the level; `fresh` if within 2 bars, else it says how far the price has moved since |
| EXPIRED | closed below the range first; failed breakout; nothing by the end of the entry window (config `entry_window`, default 09:30-14:30); or no trades in the opening range (too thin) |

## Steps

1. `check SYMBOL --write`. Read back the state, the range, the trigger and the why.
2. WAITING: offer `watch` in the background (it exits on trigger or expiry).
3. TRIGGERED and fresh: go to `/nse-exit`. Late: say the price has moved;
   plan from the trigger or `nse-exit plan --entry <current price>`.
4. EXPIRED: say why and stop. Do not look for another reason to enter.

Never places an order.
