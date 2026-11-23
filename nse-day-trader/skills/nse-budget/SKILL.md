---
name: nse-budget
description: >-
  NSE Budget Manager. Sizes the position in rupees so the loss at the stop,
  INCLUDING Indian charges (brokerage, STT, NSE transaction charge, SEBI fee,
  stamp duty, GST), stays inside the max loss per trade, the position cap and
  the buying power (no leverage unless the config turns it on, SEBI cap 5x).
  Shows the net loss at the stop, net gain at the target, net reward:risk and
  the break-even move. Writes trader/orders.json. Use when the user says
  "how many shares", "position size", "kiti shares ghyayche", "budget",
  "charges kiti", "brokerage calculator", or after nse-timemachine.
argument-hint: "[--write] [--max-loss RS] [--capital RS] [--order-type LIMIT|MARKET] | charges --buy X --sell Y"
---

# nse-budget

```bash
python3 "${CLAUDE_SKILL_DIR}/size.py" --write
python3 "${CLAUDE_SKILL_DIR}/size.py" --max-loss 300 --write
python3 "${CLAUDE_SKILL_DIR}/size.py" --order-type MARKET --write
python3 "${CLAUDE_SKILL_DIR}/size.py" charges --buy 50000 --sell 50500            # MIS
python3 "${CLAUDE_SKILL_DIR}/size.py" charges --buy 50000 --sell 50500 --product CNC
```

Settings live in `trader/config.json` (copy `config.example.json` from the
plugin root). First run: ask the user for capital, max loss a trade and daily
loss limit, and write them there. Defaults: capital Rs 1,00,000, max loss
Rs 500 a trade, daily limit Rs 1,500, 3 trades a day, leverage 1, MIS.

Charges (2026 rates, editable under `"charges"` and `"brokerage"`): brokerage
min(Rs 20, 0.03%) per executed order (discount broker; delivery free),
STT 0.025% sell (MIS) or 0.1% both sides (CNC), NSE 0.00297%, SEBI Rs 10/crore,
IPFT Rs 10/crore, stamp 0.003% buy (MIS) or 0.015% (CNC), GST 18% on
brokerage + exchange + SEBI.

## Steps

1. `--write`. Read back shares, value, loss at the stop (charges in), gain at
   the target, net R:R, the order line.
2. If 0 shares: say which limit binds. Never raise a limit to fit a trade.
3. Next: `/nse-risk`.
