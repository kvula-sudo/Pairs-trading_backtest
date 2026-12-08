import unittest
import pandas as pd
from pairs_trading import clean, add_zscore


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


