# NSE Day Trader: भारतीय शेअर बाजारासाठी Claude skills

NSE (National Stock Exchange of India) वर intraday trading करण्यासाठी Claude च्या 10 skills.
सगळे stocks scan करणे, बातम्या आणि bulk/block deals पाहणे, entry आणि exit ची वेळ
ठरवणे, पैसे लावण्याआधी तो trade 10,000 वेळा replay करणे, भारतीय charges धरून
shares मोजणे, risk तपासणे आणि paper trading करणे: हे सगळे यात आहे.

*Ten Claude skills for intraday trading on India's NSE. English summary at the end.*

> **तुम्ही "yes" म्हटल्याशिवाय कोणताही order जात नाही.** Default ला paper trading
> असते (खोटे पैसे, खरे भाव). हा financial advice नाही. SEBI च्या 2023 च्या अभ्यासानुसार
> cash segment मध्ये intraday करणाऱ्या साधारण 10 पैकी 7 लोकांचे पैसे गेले.

## Install

Claude Code मध्ये:

```
/plugin marketplace add sanjr/sanjr
/plugin install nse-day-trader@sanjr
```

किंवा skills थेट copy करा (प्रत्येक skill folder आणि `lib/`, सगळे एकाच ठिकाणी):

```bash
git clone https://github.com/sanjr/sanjr.git
mkdir -p ~/.claude/skills && cp -r sanjr/nse-day-trader/skills/* sanjr/nse-day-trader/lib ~/.claude/skills/
```

असे copy केल्यास commands `/nse-scanner` अशा असतात; plugin म्हणून install केल्यास
`/nse-day-trader:nse-scanner` अशा.

Python 3.8 किंवा त्यापुढचे लागते. `pip install` लागत नाही, कोणतीही API key लागत नाही.

## पहिल्यांदा: तुमची मर्यादा ठरवा

ज्या folder मधून trading करणार तिथे `trader/config.json` बनवा
(`config.example.json` copy करा) आणि आकडे बदला:

| key | अर्थ | default |
| --- | --- | --- |
| `capital` | खात्यातले भांडवल (₹) | 1,00,000 |
| `max_loss_per_trade` | एका trade मध्ये जास्तीत जास्त तोटा, charges धरून | 500 |
| `daily_loss_limit` | एका दिवसाचा जास्तीत जास्त तोटा | 1,500 |
| `max_trades_per_day` | दिवसातले trades | 3 |
| `min_reward_risk` | charges नंतर target : stop | 1.5 |
| `leverage` | 1 = margin नाही (SEBI ची मर्यादा 5x) | 1 |
| `entry_window` | entry फक्त या वेळेत | 09:30 ते 14:30 |
| `flat_by` | या वेळेपर्यंत position बंद | 15:05 |
| `paper` | `true` = फक्त paper trading | true |

## रोजचा क्रम

```
scanner → news → entry → exit → timemachine → budget → risk → broker → alerts
```

उदाहरण: TCS, सोमवार 23 नोव्हेंबर 2026, खरा data (हेच आकडे tests मध्ये तपासले जातात):

1. **`/nse-scanner`** (10:15 AM, सगळे 2,418 stocks): 281 stocks नी 9:15 ते 9:30 च्या
   range च्या वर close केले. TCS त्यापैकी एक: range 2404.90 ते 2434.40, आणि
   9:45 चा 5-मिनिटांचा close 2443.60.
2. **`/nse-news TCS`**: +3.5%, volume सरासरीच्या तिप्पट, IT शेअर्स पुढे.
3. **`/nse-entry TCS`**: 9:45 AM ला TRIGGERED, entry 2443.60.
4. **`/nse-exit`**: stop 2419.60 (range चा मध्यबिंदू), target 2491.60 (2R), 3:05 PM पर्यंत बाहेर.
5. **`/nse-timemachine`**: 10,000 replays मध्ये target आधी 3.4%, stop आधी 49.4%.
   मागच्या 59 दिवसांत हा नियम 26 वेळा लागला: 1 target, 11 stop. निकाल: "Strongly toward the stop".
   **पैसे लावण्याआधी हे दिसणे हाच Time Machine चा उद्देश आहे.**
6. **`/nse-budget`**: ₹500 मर्यादा, म्हणून 18 shares (₹43,984). Stop लागला तर तोटा ₹478.58,
   त्यात ₹46.58 charges (brokerage, STT, exchange, SEBI, stamp, GST).
7. **`/nse-risk`**: 18 checks, PASS किंवा BLOCK कारणासह. 10:15 ला तोच order BLOCK
   होतो, कारण भाव entry पासून 1.5R पुढे गेला होता (chasing).
8. **`/nse-broker`**: order साध्या शब्दांत दाखवतो. तुम्ही "yes" म्हटल्यावरच paper
   मध्ये fill होतो. Limit order भाव परत येईपर्यंत थांबते.
9. **`/nse-alerts`**: stop, target आणि 3:05 PM ला alert.

## Website (charts सह dashboard)

सगळे tools तुमच्या browser मध्ये, charts सह:

```bash
python3 web/app.py --open
```

किंवा Windows वर `start-dashboard.bat` वर double-click करा (Mac/Linux: `./start-dashboard.sh`).
Page `http://127.0.0.1:8765` वर उघडते, आणि फक्त तुमच्या computer वरच चालते.

- Candlestick chart वर opening range, entry, stop आणि target च्या रेषा, आणि Time Machine चा fan chart (5/25/50/75/95%)
- Scanner: एका click ने कोणत्याही stock चा chart आणि संपूर्ण plan
- Stop / target बदलला की Time Machine, budget आणि risk पुन्हा मोजले जातात
- **Replay:** जुना दिवस निवडा, −5m / +5m ने वेळ पुढे-मागे करा, आणि "पुढचे bars दाखवा" ने पुढे काय झाले ते पाहा
- Paper order: Risk PASS असेल आणि तुम्ही **yes** टाइप केले तरच
- बातम्या, bulk/block deals, paper positions आणि P&L, ⚙ मध्ये तुमच्या मर्यादा
- **Live mode:** बाजार चालू असताना भाव आणि चालू candle दर 15 seconds ला आपोआप बदलतात (Upstox च्या 1-मिनिट data मुळे साधारण 1 मिनिट उशीर). नवीन 5-मिनिटांचा bar पूर्ण झाला की entry, plan, Time Machine आणि risk आपोआप पुन्हा मोजले जातात. उघडे paper positions दर मिनिटाला तपासले जातात.

Website आणि Claude दोघे एकच `trader/` folder वापरतात, त्यामुळे दोन्हीकडे एकच हिशोब दिसतो.

## Skills

| command | काम |
| --- | --- |
| `/nse-scanner` | सगळे NSE stocks किंवा Nifty list: opening-range breakout, 20-day breakout, bull flag, oversold |
| `/nse-news` | आजची हालचाल, बातम्या (tags सह), त्या stock मधले bulk/block deals |
| `/nse-deals` | NSE चे bulk आणि block deals: कोणी, किती, कोणत्या भावाला |
| `/nse-entry` | प्रत्येक 5-मिनिटांच्या bar वर WAITING / TRIGGERED / EXPIRED |
| `/nse-exit` | entry आधीच stop आणि target, stock च्या tick प्रमाणे |
| `/nse-timemachine` | उरलेला दिवस 10,000 वेळा replay, आणि तोच नियम मागच्या 59 दिवसांवर |
| `/nse-budget` | charges धरून shares, आणि stop व target वर नक्की नफा-तोटा |
| `/nse-risk` | तुमच्या मर्यादा, entry ची वेळ, circuit, liquidity: PASS / BLOCK |
| `/nse-broker` | paper trading (खरे भाव) आणि Zerodha Kite साठी order ticket |
| `/nse-alerts` | भाव, stop, target किंवा वेळ आली की alert |
| `/nse-dashboard` | वरची website सुरू करतो |

## Data कुठून येतो

| काय | कुठून |
| --- | --- |
| 1 आणि 5 मिनिटांचे, आणि daily candles | Upstox चा public historical-candle API (login लागत नाही) |
| stocks ची यादी, tick size | Upstox ची public instrument file + NSE ची EQUITY_L.csv (ETFs वगळून) |
| Nifty lists, price bands, bulk/block deals | NSE archive (nsearchives.nseindia.com) |
| सुट्ट्या, Muhurat / विशेष sessions | Upstox market-holidays API (cache होतो, आणि बरोबर एक backup यादी पण आहे) |
| बातम्या | Google News RSS (India) |

**3 ऑगस्ट 2026 पासून** NSE वर 3:15 PM नंतर closing auction असते: 3:15 ते 3:29 मध्ये
continuous trading होत नाही. सगळे tools 9:15 ते 3:15 हेच trading तास धरतात.

## मर्यादा

- फक्त long (खरेदी) trades. Short selling, F&O, options यात नाहीत.
- Earnings analyst नाही: NSE चे results API bots ना block करतात, आणि मोफत पर्याय नाही.
- मोफत data उशिरा येऊ शकतो किंवा चुकीचा असू शकतो. महत्त्वाचे काहीही broker कडे तपासा.
- Charges चे दर 2026 चे आहेत, आणि ते `trader/config.json` मध्ये बदलता येतात.

## Tests

```bash
python3 -m unittest discover -s tests -v              # offline, खऱ्या data चे fixtures (23 tests)
python3 tests/live_universe.py --list all --date 2026-11-23 --at 10:15   # live, सगळे NSE stocks
```

Live test सगळ्या 2,418 NSE companies वर एकाच वेळी scanner, entry, exit, budget आणि risk
चालवतो, आणि 40 triggered stocks वर Time Machine. 23 नोव्हेंबर 2026 ला: 0 crashes.

---

## English summary

Ten Claude skills for long-only intraday trading on NSE India: scanner (every
NSE company or a Nifty list), news + bulk/block deals, entry timer, exit
planner, a Time Machine that replays the session 10,000 times from the
stock's own last 59 sessions, budget sizing with Indian charges (brokerage,
STT, exchange, SEBI, stamp, GST), an 18-check risk manager, a paper broker
on real prices with Zerodha Kite MCP tickets for real orders, and price
alerts. Standard-library Python, free public data (Upstox candles, NSE
archives, Google News). Handles IST, NSE holidays, Muhurat sessions and the
3:15 PM closing auction. Nothing is ever placed without the user's typed yes;
paper trading is the default. Not financial advice.

Plus a local web dashboard (`web/app.py`) with TradingView Lightweight Charts (Apache-2.0, bundled in web/vendor).

Credits: the skill-chain design follows Jake Schincariol's MIT-licensed
day-trader-skill; see THIRD_PARTY_NOTICES.md.
