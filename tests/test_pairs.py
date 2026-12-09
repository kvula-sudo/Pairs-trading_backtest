import unittest
import pandas as pd
from pairs_trading import clean, add_zscore, add_signals, add_returns


class TestClean(unittest.TestCase):
    def test_removes_days_with_missing_prices(self):
        prices = pd.DataFrame({"KO": [1.0, None], "PEP": [2.0, 3.0]})
        self.assertEqual(len(clean(prices)), 1)


class TestZScore(unittest.TestCase):
    def test_sudden_jump_gives_high_zscore(self):
        prices = pd.DataFrame({"KO": [100.0, 101.0] * 30 + [110.0],
                               "PEP": [100.0] * 61})
        df = add_zscore(prices)
        self.assertTrue(df["z"].iloc[:59].isna().all())  # not enough history
        self.assertGreater(df["z"].iloc[-1], 2)


class TestAddSignals(unittest.TestCase):
    def test_enter_hold_and_exit(self):
        nan = float("nan")
        z = [nan, 0, 2.5, 1.5, 0.7, 0.3, 0, -2.5, -1.0, -0.4, 0]
        df = pd.DataFrame({"z": z})
        result = add_signals(df)
        expected = [0, 0, -1, -1, -1, 0, 0, 1, 1, 0, 0]
        self.assertEqual(result["position"].tolist(), expected)

    def test_no_direct_flip(self):
        df = pd.DataFrame({"z": [2.5, -2.5]})
        result = add_signals(df)
        self.assertEqual(result["position"].tolist(), [-1, -1])

    def test_does_not_modify_input(self):
        df = pd.DataFrame({"z": [0.0, 2.5]})
        add_signals(df)
        self.assertNotIn("position", df.columns)


class TestAddReturns(unittest.TestCase):
    def test_position_is_shifted_one_day(self):
        df = pd.DataFrame({"spread": [0.0, 0.1, 0.3, 0.3],
                           "position": [0, 1, 1, 0]})
        r = add_returns(df, cost=0)["strategy_return"].tolist()
        self.assertEqual(r[1], 0)           # position only decided on day 1
        self.assertAlmostEqual(r[2], 0.2)   # first day it earns the move

    def test_cost_only_when_position_changes(self):
        df = pd.DataFrame({"spread": [0.0] * 5,
                           "position": [0, 1, 1, 0, 0]})
        r = add_returns(df, cost=0.01)["strategy_return"].tolist()
        expected = [0, 0, -0.01, 0, -0.01]  # charged on open and on close
        for got, want in zip(r, expected):
            self.assertAlmostEqual(got, want)