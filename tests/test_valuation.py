import unittest
from openfinance import discounted_cash_flow, comparable_valuation


class ValuationTest(unittest.TestCase):
    def test_constant_perpetuity(self):
        result = discounted_cash_flow([10, 10], 0.10, 0, 20, 10)
        self.assertAlmostEqual(result.enterprise_value, 100)
        self.assertAlmostEqual(result.equity_value, 80)
        self.assertAlmostEqual(result.value_per_share, 8)

    def test_net_cash(self):
        result = discounted_cash_flow([10], 0.10, 0, -20, 10)
        self.assertAlmostEqual(result.equity_value, 120)

    def test_valuation_sensitivity(self):
        self.assertGreater(discounted_cash_flow([10], .08, .02, 0, 1).value_per_share,
                           discounted_cash_flow([10], .10, .02, 0, 1).value_per_share)

    def test_invalid_inputs(self):
        for args in [([], .1, .02, 0, 1), ([10], .02, .02, 0, 1),
                     ([10], .1, 0, 0, 0), ([float("nan")], .1, 0, 0, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                discounted_cash_flow(*args)

    def test_comparables(self):
        self.assertEqual(comparable_valuation(10, [7, 9, 11], 20), (9, 90, 70))

    def test_bad_comparables(self):
        with self.assertRaises(ValueError):
            comparable_valuation(10, [], 0)


if __name__ == "__main__":
    unittest.main()
