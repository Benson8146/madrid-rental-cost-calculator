import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rental_cost import calculate, format_report


class TestRentalCost(unittest.TestCase):
    def test_agency_fee_raises_effective_monthly(self):
        # EUR 1,000 rent + EUR 1,125.30 fee over 12 months.
        cost = calculate(rent=1000, agency_fee=1125.30)
        self.assertAlmostEqual(cost.effective_monthly, 1093.775)
        self.assertAlmostEqual(cost.upfront, 3125.30)

    def test_no_fee_effective_equals_rent(self):
        cost = calculate(rent=1075)
        self.assertEqual(cost.effective_monthly, 1075)
        self.assertEqual(cost.upfront, 2150)

    def test_deposit_is_not_a_cost(self):
        # A bigger deposit needs more cash upfront but is refundable,
        # so it must not change the effective monthly cost.
        small = calculate(rent=1200, deposit_months=1)
        large = calculate(rent=1200, deposit_months=2)
        self.assertEqual(small.effective_monthly, large.effective_monthly)
        self.assertGreater(large.upfront, small.upfront)

    def test_cheaper_headline_can_cost_more(self):
        with_fee = calculate(rent=1000, agency_fee=1125.30)
        without_fee = calculate(rent=1075)
        self.assertGreater(
            with_fee.effective_monthly, without_fee.effective_monthly
        )

    def test_invalid_input_rejected(self):
        with self.assertRaises(ValueError):
            calculate(rent=0)
        with self.assertRaises(ValueError):
            calculate(rent=1000, agency_fee=-1)

    def test_report_mentions_budget(self):
        report = format_report(calculate(rent=1000, agency_fee=1125.30),
                               budget=1200)
        self.assertIn("within", report)


if __name__ == "__main__":
    unittest.main()
