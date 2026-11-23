"""Offline tests on real NSE data captured 2026-11-23 (Upstox candles, NSE archive files).

  python3 -m unittest discover -s tests -v

No network: NSE_OFFLINE is set, and every fetch goes to tests/fixtures.
"""

import datetime
import gzip
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = os.path.join(ROOT, "tests", "fixtures")
os.environ["NSE_OFFLINE"] = "1"
sys.path.insert(0, os.path.join(ROOT, "lib"))
import nsecore as n  # noqa: E402
import deals  # noqa: E402

D = datetime.date(2026, 11, 23)


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


scan = load("scan", "skills/nse-scanner/scan.py")
entry = load("entry", "skills/nse-entry/entry.py")
exitp = load("exitp", "skills/nse-exit/exit.py")
tm = load("tm", "skills/nse-timemachine/timemachine.py")
size = load("size", "skills/nse-budget/size.py")
risk = load("risk", "skills/nse-risk/check.py")
ticket = load("ticket", "skills/nse-broker/ticket.py")


def fx(name, minutes=5):
    with gzip.open(os.path.join(FIX, name + ".json.gz"), "rt") as f:
        return n.parse_candles(json.load(f), minutes)


INST = {
    "TCS": {"key": "NSE_EQ|INE467B01029", "isin": "INE467B01029", "name": "TATA CONSULTANCY SERV LT",
            "short": "Tata Consultancy Services", "tick": 0.1, "series": "EQ"},
    "INFY": {"key": "NSE_EQ|INE009A01021", "isin": "INE009A01021", "name": "INFOSYS LIMITED",
             "short": "Infosys", "tick": 0.1, "series": "EQ"},
    "RELIANCE": {"key": "NSE_EQ|INE002A01018", "isin": "INE002A01018", "name": "RELIANCE INDUSTRIES LTD",
                 "short": "Reliance Industries", "tick": 0.1, "series": "EQ"},
}
HIST = {}


def fake_history(symbol, start, end, minutes=5, today=None):
    bars = HIST[(symbol, minutes)]
    return [b for b in bars if start <= b.t.date() <= end]


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with gzip.open(os.path.join(FIX, "holidays-2026.json.gz"), "rt") as f:
            n._calendar = n.parse_holidays(json.load(f))
        n._instruments = INST
        HIST[("TCS", 5)] = fx("TCS-5m-2026-08-10_2026-11-20") + fx("TCS-5m-2026-11-23")
        HIST[("INFY", 5)] = fx("INFY-5m-2026-11-23")
        HIST[("INFY", 1)] = fx("INFY-1m-2026-11-23", 1)
        HIST[("RELIANCE", 5)] = fx("RELIANCE-5m-2026-11-23")
        n.history = fake_history

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.environ["NSE_TRADER_DIR"] = self.tmp
        self.cfg = n.load_config()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def day(self, sym, d=D):
        return n.continuous(fake_history(sym, d, d))


class TestCalendar(Base):
    def test_sessions(self):
        self.assertEqual(n.session(D)[:2], (n.OPEN, datetime.time(15, 15)))
        self.assertIsNone(n.session(datetime.date(2026, 11, 24)))            # Guru Nanak Jayanti
        self.assertIn("Guru Nanak", n.closed_reason(datetime.date(2026, 11, 24)))
        self.assertIsNone(n.session(datetime.date(2026, 11, 21)))            # Saturday
        self.assertEqual(n.session(datetime.date(2026, 7, 15))[1], datetime.time(15, 30))   # before the closing auction
        self.assertEqual(n.session(datetime.date(2026, 11, 8))[0], datetime.time(14, 20))   # Muhurat, a Sunday
        self.assertEqual(n.session(datetime.date(2026, 2, 19))[:2], (n.OPEN, datetime.time(15, 30)))  # settlement holiday trades
        self.assertEqual(n.next_trading_day(D), datetime.date(2026, 11, 25))

    def test_market_status(self):
        self.assertEqual(n.market_status(datetime.datetime(2026, 11, 23, 10, 0))[0], "open")
        self.assertEqual(n.market_status(datetime.datetime(2026, 11, 23, 9, 5))[0], "pre-open")
        self.assertEqual(n.market_status(datetime.datetime(2026, 11, 23, 15, 20))[0], "closed")
        self.assertEqual(n.market_status(datetime.datetime(2026, 11, 24, 10, 0))[0], "closed")


class TestBarsAndMoney(Base):
    def test_continuous_session(self):
        bars = self.day("TCS")
        self.assertEqual(len(bars), 72)
        self.assertEqual(bars[0].t.time(), n.OPEN)
        self.assertEqual(bars[-1].t.time(), datetime.time(15, 10))
        old = n.continuous(fx("TCS-5m-2026-07-15"))
        self.assertEqual(len(old), 75)

    def test_bar_end_and_closed(self):
        one = HIST[("INFY", 1)]
        self.assertEqual(n.bar_end(one[0]), datetime.datetime(2026, 11, 23, 9, 16))
        five = self.day("INFY")
        self.assertEqual(n.bar_end(five[0]), datetime.datetime(2026, 11, 23, 9, 20))
        self.assertEqual(len(n.closed_bars(five, datetime.datetime(2026, 11, 23, 9, 34))), 3)

    def test_opening_range(self):
        oh, ol, k = n.opening_range(self.day("TCS"), 15)
        self.assertEqual((oh, ol, k), (2434.4, 2404.9, 3))
        thin = [b for b in self.day("TCS") if b.t.time() != n.OPEN]
        self.assertEqual(n.opening_range(thin, 15), (2430.0, 2404.9, 2))   # a thin stock: the bars it has
        late = [b for b in self.day("TCS") if b.t.time() >= datetime.time(9, 30)]
        self.assertIsNone(n.opening_range(late, 15))                      # nothing traded in the range

    def test_round_tick_and_inr(self):
        self.assertEqual(n.round_tick(2419.65, 0.1, "down"), 2419.6)
        self.assertEqual(n.round_tick(2491.61, 0.1, "up"), 2491.7)
        self.assertEqual(n.round_tick(100.03, 0.05, "nearest"), 100.05)
        self.assertEqual(n.inr(12345678.5), "Rs 1,23,45,678.50")
        self.assertEqual(n.inr(-359.97), "-Rs 359.97")
        self.assertEqual(n.inr(999), "Rs 999.00")

    def test_charges_intraday(self):
        c = n.charges(50000, 50500, self.cfg)
        self.assertAlmostEqual(c["brokerage"], 15 + 15.15, places=2)    # 0.03% under the Rs 20 cap
        self.assertEqual(c["stt"], 13)                                   # 0.025% of the sell, rounded
        self.assertAlmostEqual(c["stamp"], 1.5, places=2)                # 0.003% of the buy
        self.assertAlmostEqual(c["total"], 53.84, places=2)
        big = n.charges(500000, 500000, self.cfg)
        self.assertEqual(big["brokerage"], 40)                           # Rs 20 cap per order

    def test_charges_delivery(self):
        c = n.charges(100000, 100000, self.cfg, "CNC")
        self.assertEqual(c["brokerage"], 0)
        self.assertEqual(c["stt"], 200)                                  # 0.1% both sides
        self.assertAlmostEqual(c["stamp"], 15, places=2)

    def test_indicators(self):
        closes = [b.c for b in fx("TCS-1d-2025-11-01_2026-11-23", 1440)]
        r = n.rsi(closes)
        self.assertTrue(0 < r < 100)
        self.assertIsNone(n.rsi([1, 2, 3]))
        self.assertEqual(n.sma([1, 2, 3, 4], 2), 3.5)


class TestScannerAndEntry(Base):
    def test_orb_tcs(self):
        bars = n.closed_bars(self.day("TCS"), datetime.datetime(2026, 11, 23, 10, 15))
        r = scan.orb_check(bars, None, 15)
        self.assertEqual(r["status"], "breakout")
        self.assertEqual(r["trigger_close"], 2443.6)
        self.assertEqual(r["trigger_time"], "9:45 AM")
        self.assertEqual(r["trigger_bar"], 5)

    def test_orb_reliance_breakdown(self):
        bars = n.closed_bars(self.day("RELIANCE"), datetime.datetime(2026, 11, 23, 10, 15))
        self.assertEqual(scan.orb_check(bars, None, 15)["status"], "breakdown")

    def test_entry_states(self):
        sym, setup = "TCS", {"kind": "orb"}
        st = lambda hhmm: entry.evaluate(sym, n.closed_bars(self.day(sym), datetime.datetime.combine(D, n.parse_hhmm(hhmm))),
                                         D, datetime.datetime.combine(D, n.parse_hhmm(hhmm)), setup, 15, self.cfg)
        self.assertEqual(st("09:25")["status"], "waiting")
        self.assertEqual(st("09:40")["status"], "waiting")
        e = st("09:50")
        self.assertEqual((e["status"], e["entry"], e["fresh"]), ("triggered", 2443.6, True))
        self.assertFalse(st("10:15")["fresh"])
        r = entry.evaluate("RELIANCE", n.closed_bars(self.day("RELIANCE"), datetime.datetime(2026, 11, 23, 11, 0)),
                           D, datetime.datetime(2026, 11, 23, 11, 0), setup, 15, self.cfg)
        self.assertEqual(r["status"], "expired")
        self.assertIn("below the opening range", r["why"])

    def test_level_needs_cross_from_below(self):
        now = datetime.datetime(2026, 11, 23, 14, 0)
        r = entry.evaluate("RELIANCE", n.closed_bars(self.day("RELIANCE"), now), D, now,
                           {"kind": "level", "level": 1360.0}, 15, self.cfg)
        self.assertEqual(r["status"], "triggered")
        self.assertEqual(r["trigger_time"], "11:20 AM")

    def test_daily_setups(self):
        bars = fx("TCS-1d-2025-11-01_2026-11-23", 1440)
        setups, facts = scan.daily_setups(bars)
        self.assertIn("rsi14", facts)
        self.assertEqual(scan.daily_setups(bars[:10])[0], [])


class A(object):
    def __init__(self, **kw):
        self.__dict__.update(kw)


def plan_args(**kw):
    base = dict(symbol=None, entry=None, or_high=None, or_low=None, entry_time=None, stop=None, target=None,
                date=None, flat_by=None)
    base.update(kw)
    return A(**base)


class TestPlanSizeRisk(Base):
    def make_entry(self, sym="TCS", hhmm="09:50"):
        now = datetime.datetime.combine(D, n.parse_hhmm(hhmm))
        e = entry.evaluate(sym, n.closed_bars(self.day(sym), now), D, now, {"kind": "orb"}, 15, self.cfg)
        n.write_json(n.tpath("entry.json"), e)
        return e

    def test_exit_plan(self):
        self.make_entry()
        p = exitp.build(plan_args(), self.cfg)
        self.assertEqual((p["entry"], p["stop"], p["target"]), (2443.6, 2419.6, 2491.6))
        self.assertEqual(p["risk_per_share"], 24.0)
        self.assertEqual(p["flat_by"], "15:05")
        p2 = exitp.build(plan_args(stop="or-low", target="1.5R"), self.cfg)
        self.assertEqual((p2["stop"], p2["target"]), (2404.9, 2501.7))
        with self.assertRaises(n.NSEError):
            exitp.build(plan_args(stop="price:2450"), self.cfg)
        with self.assertRaises(n.NSEError):
            exitp.build(plan_args(stop="pct:0.05"), self.cfg)

    def test_size_respects_max_loss(self):
        self.make_entry()
        p = exitp.build(plan_args(), self.cfg)
        s = size.size(p, self.cfg)
        self.assertEqual(s["qty"], 18)
        self.assertLessEqual(s["loss_at_stop"], 500)
        self.assertAlmostEqual(s["loss_at_stop"], 478.58, places=2)
        for ml in (100, 250, 777, 5000):
            self.cfg["max_loss_per_trade"] = ml
            try:
                s = size.size(p, self.cfg)
            except n.NSEError:
                continue
            self.assertLessEqual(s["loss_at_stop"], ml)
            self.assertLessEqual(s["value"], self.cfg["capital"] * self.cfg["max_position_pct"] / 100)

    def test_risk_checks(self):
        self.make_entry()
        p = exitp.build(plan_args(), self.cfg)
        s = size.size(p, self.cfg)
        o = {"symbol": "TCS", "date": p["date"], "qty": s["qty"], "price": p["entry"], "plan_entry": p["entry"],
             "stop": p["stop"], "target": p["target"], "flat_by": p["flat_by"], "product": "MIS",
             "loss_at_stop": s["loss_at_stop"], "net_reward_risk": s["net_reward_risk"], "risk_per_share": 24.0}
        res, _ = risk.check_order(o, self.cfg, datetime.datetime(2026, 11, 23, 9, 50), live=False)
        self.assertTrue(all(c["ok"] for c in res if c["hard"]), [c for c in res if not c["ok"]])
        late, _ = risk.check_order(o, self.cfg, datetime.datetime(2026, 11, 23, 14, 45), live=False)
        self.assertIn("entry window", [c["check"] for c in late if not c["ok"]])
        self.cfg["min_reward_risk"] = 2.5
        rr, _ = risk.check_order(o, self.cfg, datetime.datetime(2026, 11, 23, 9, 50), live=False)
        self.assertIn("reward:risk", [c["check"] for c in rr if not c["ok"]])


class TestTimeMachine(Base):
    def test_pool_and_simulation(self):
        sessions = tm.full_sessions(HIST[("TCS", 5)], D, 59)
        self.assertEqual(len(sessions), 59)
        self.assertEqual(sessions[-1][0], datetime.date(2026, 11, 20))
        self.assertTrue(all(len(x[1]) == 72 for x in sessions))
        pool = tm.build_pool(sessions)
        mc = tm.simulate(pool, 2443.6, 2419.6, 2491.6, 5, 69, 3000, 19, 2)
        self.assertAlmostEqual(mc["p_target"] + mc["p_stop"] + mc["p_neither"], 1.0, places=3)
        again = tm.simulate(pool, 2443.6, 2419.6, 2491.6, 5, 69, 3000, 19, 2)
        self.assertEqual(mc["p_target"], again["p_target"])            # seeded: repeatable
        self.assertGreater(mc["p_stop"], mc["p_target"])                # TCS's last 59 days: the stop came first more often

    def test_history_replay(self):
        sessions = tm.full_sessions(HIST[("TCS", 5)], D, 59)
        h = tm.history_replay(sessions, {"or_minutes": 15, "stop": "or-mid", "target_r": 2.0}, 69, 0.1, 62)
        self.assertEqual(h["target"] + h["stop"] + h["close"], h["triggered"])
        self.assertEqual((h["triggered"], h["target"], h["stop"]), (26, 1, 11))

    def test_run_from_plan(self):
        TestPlanSizeRisk.make_entry(self)
        p = exitp.build(plan_args(), self.cfg)
        n.write_json(n.tpath("plan.json"), p)
        doc = tm.run(A(symbol=None, until=None, sessions=59, replays=2000, seed=19, window=2))
        self.assertEqual(doc["entry_bar"], 5)
        self.assertEqual(doc["entry_time"], "9:45 AM")
        self.assertIn("toward the stop", doc["verdict"])


class TestPaperBroker(Base):
    def test_fill_and_stop(self):
        led = {"positions": [{"id": "P001", "order_id": "x", "symbol": "INFY", "date": "2026-11-23", "qty": 44,
                              "fill": 1120.9, "fill_time": "2026-11-23 09:51", "stop": 1113.9, "target": 1141.2,
                              "flat_by": "15:05", "product": "MIS", "status": "open"}], "log": []}
        hit = ticket.walk(led["positions"][0], datetime.datetime(2026, 11, 23, 12, 0))
        self.assertEqual(hit[2], "stop")
        self.assertEqual(hit[1], datetime.datetime(2026, 11, 23, 11, 1))
        ticket.close_pos(led["positions"][0], hit[0], hit[1], hit[2], self.cfg, led)
        p = led["positions"][0]
        self.assertAlmostEqual(p["gross_pnl"], -308.0, places=2)
        self.assertLess(p["net_pnl"], p["gross_pnl"])
        self.assertIsNone(ticket.walk(dict(led["positions"][0], status="open"), datetime.datetime(2026, 11, 23, 10, 30)))

    def test_pending_limit(self):
        p = {"id": "P002", "symbol": "INFY", "date": "2026-11-23", "qty": 10, "limit": 1110.0,
             "placed": "2026-11-23 10:00", "stop": 1100.0, "target": 1140.0, "flat_by": "15:05",
             "cancel_by": "14:30", "status": "pending"}
        st, why = ticket.try_fill_pending(p, datetime.datetime(2026, 11, 23, 14, 0))
        self.assertEqual(st, "filled")
        self.assertLessEqual(p["fill"], 1110.0)
        q = dict(p, limit=1000.0, status="pending")
        self.assertEqual(ticket.try_fill_pending(q, datetime.datetime(2026, 11, 23, 15, 0))[0], "cancelled")


class TestDeals(Base):
    def test_bulk_block_parse_and_dedupe(self):
        cache = os.path.join(n.trader_dir(), "cache")
        os.makedirs(cache, exist_ok=True)
        shutil.copy(os.path.join(FIX, "bulk-2026-11-23.csv"), os.path.join(cache, "bulk.csv"))
        shutil.copy(os.path.join(FIX, "block-2026-11-23.csv"), os.path.join(cache, "block.csv"))
        rows = deals.all_deals()
        self.assertTrue(rows)
        aj = [r for r in rows if r["symbol"] == "AJMERA"]
        self.assertEqual(len(aj), 4)
        keys = [(r["symbol"], r["client"], r["side"], r["qty"], r["price"]) for r in rows]
        self.assertEqual(len(keys), len(set(keys)))                     # a block trade in both files counted once


if __name__ == "__main__":
    unittest.main()
