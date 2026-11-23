---
name: nse-news
description: >-
  NSE News Monitor. For each stock: today's move (change, gap, volume vs
  average), the latest headlines from Google News India searched by the
  company's full name and tagged (results, order win, deal/stake, corporate
  action, fundraise, regulatory, analyst, rating, management, operations),
  and the day's NSE bulk/block deals in it. Use when the user says "any news
  on", "why is X up", "batmya", "kay news aahe", "what moved", "check the
  headlines", or after /nse-scanner.
argument-hint: "--tickers SYM1,SYM2 | --from-scan | --from-plan [--hours 24]"
---

# nse-news

```bash
python3 "${CLAUDE_SKILL_DIR}/news.py" --tickers RELIANCE,TCS
python3 "${CLAUDE_SKILL_DIR}/news.py" --from-scan --top 8 --hours 12
python3 "${CLAUDE_SKILL_DIR}/news.py" --from-plan --write
```

## Steps

1. Run it. For each stock: the move, the 3-5 most relevant headlines with
   time (IST) and tags, and any bulk/block deal.
2. Point out event risk: results this week, a regulatory headline, a big
   block deal. A day trade is out before the close, but news moves intraday too.
3. Headlines are unofficial. Anything that matters must be checked in the
   company's announcement on nseindia.com (Corporate Filings).
