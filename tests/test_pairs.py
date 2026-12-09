import unittest
import pandas as pd
from pairs_trading import clean, add_zscore, add_signals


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