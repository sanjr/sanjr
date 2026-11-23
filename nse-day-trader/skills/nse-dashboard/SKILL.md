---
name: nse-dashboard
description: >-
  Opens the NSE Day Trader as a website on the user's own computer: candlestick
  charts with the opening range, entry, stop and target drawn on them, the Time
  Machine fan chart, scanner table, budget and risk cards, paper orders with a
  typed yes, news and bulk/block deals, and a replay mode that steps a past day
  5 minutes at a time. Use when the user says "show it as a website", "open the
  dashboard", "charts dakhav", "website var dakhav", "chart madhe bagh".
argument-hint: "[--port 8765]"
---

# nse-dashboard

Start it in the background (it keeps running) from the folder the user trades in,
so it shares their trader/ files with the other skills:

```bash
python3 "${CLAUDE_SKILL_DIR}/../../web/app.py" --open          # plugin layout
python3 "${CLAUDE_SKILL_DIR}/../web/app.py" --open             # if copied to ~/.claude/skills
```

Then tell the user: open http://127.0.0.1:8765 (it may already have opened).
It listens on this computer only. Ctrl+C (or stopping the background task) ends it.

What they can do there, in plain words:
- Type a symbol and press पाहा, or run a scan and click a row.
- Replay: pick a date and time, step with −5m / +5m; tick "पुढचे bars दाखवा" to see how the day went on.
- Change the stop rule or target and everything recomputes.
- Paper order: only when Risk says PASS, and only after typing yes.
- ⚙ मर्यादा: capital and loss limits, saved to trader/config.json.

Real orders are never placed from the page.
