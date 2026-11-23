---
name: nse-scanner
description: >-
  NSE Chart Scanner for Indian stocks. Scans every NSE company (about 2,400,
  ETFs excluded) or a Nifty list for opening-range breakouts during the day,
  and for end-of-day setups before the open (20-day breakout, bull flag,
  reclaimed 20-day average, oversold, oversold bounce), with price and
  turnover filters. Free Upstox candle data, India time. Use when the user
  says "scan the market", "what's breaking out", "NSE scanner", "ORB scan",
  "kon-te shares breakout zhale", "aaj kay chalu aahe", "pre-market setups",
  "nifty 200 scan", or starts the day's trading routine.
argument-hint: "orb [--list nifty200|nifty500|all] [--at HH:MM] | daily [--list ...]"
---

# nse-scanner

Finds candidates. It does not pick trades: everything it lists still goes
through entry, exit, the Time Machine, budget and risk. Reply in the user's
language (Marathi, Hindi or English, as they write).

`${CLAUDE_SKILL_DIR}` is this skill's folder.

```bash
python3 "${CLAUDE_SKILL_DIR}/scan.py" orb                          # Nifty 200, opening-range breakouts so far today
python3 "${CLAUDE_SKILL_DIR}/scan.py" orb --list all --write       # every NSE company (~2,400), ~1.5 min
python3 "${CLAUDE_SKILL_DIR}/scan.py" orb --at 10:15 --date 2026-11-23   # replay a past session
python3 "${CLAUDE_SKILL_DIR}/scan.py" daily --list nifty500 --write      # setups from the last completed session
python3 "${CLAUDE_SKILL_DIR}/scan.py" daily --setup breakout_20d
python3 "${CLAUDE_SKILL_DIR}/scan.py" universe --list nifty50
```

Lists: `nifty50`, `nifty100`, `nifty200` (default), `nifty500`, `midcap150`,
`smallcap250`, `bank`, `all`, `all+etf`, `RELIANCE,TCS,...` or a file of symbols.
Flags: `--top N`, `--json`, `--write` (trader/scan.json), `--min-turnover CR`
(orb: turnover so far today, default Rs 1 crore), `--minutes 5|15|30` (range).

## What it means

- **ORB**: the opening range is the high and low of 9:15 to 9:30 AM (15
  minutes). A breakout is the first 5-minute bar that *closes* above the high.
  "Back inside" means it broke out but the last close is under the high again.
- **Daily** uses the last completed session: before 3:15 PM that is
  yesterday's, after it today's. Filters: price at least `min_price` (Rs 50)
  and 20-day average turnover at least `min_turnover_cr` (Rs 10 crore), both
  from trader/config.json.
- NSE continuous trading is 9:15 AM to 3:15 PM; after 3:15 a closing auction
  runs (since 2026-08-03), so no bars after 3:15 are used.

## Steps

1. Before the open: `daily --write`. After 9:30 AM: `orb --write`.
2. Show the top hits as a table: symbol, range, trigger, time, turnover.
3. Offer `/nse-news` on the top few, then `/nse-entry SYMBOL` for one the
   user picks. Never pick for them.

## Rules

- A scan hit is not a buy signal. Say so once.
- If the market is closed (weekend, NSE holiday), say which and offer `--date`
  for a replay.
- Not financial advice. SEBI's 2023 study: about 7 in 10 intraday traders in
  the cash segment lost money.
