import unittest
import pandas as pd
from pairs_trading import clean


class TestClean(unittest.TestCase):
    def test_removes_days_with_missing_prices(self):
        prices = pd.DataFrame({"KO": [1.0, None], "PEP": [2.0, 3.0]})
        self.assertEqual(len(clean(prices)), 1)