import math
import unittest
from fractions import Fraction

from malicefloor_lab import core


class TestAbstractNumbers(unittest.TestCase):
    def test_wage_per_task_one_cent(self):
        self.assertEqual(core.wage_per_task(), Fraction(1, 100))

    def test_seconds_per_task(self):
        self.assertEqual(core.seconds_per_task(), Fraction(18))

    def test_screening_cost(self):
        self.assertEqual(core.screening_cost_per_task(), Fraction(1, 450))

    def test_threshold_is_two_ninths(self):
        self.assertEqual(core.usable_threshold(), Fraction(2, 9))
        # Printed 22.22% is the rounded value of 2/9.
        self.assertAlmostEqual(float(core.usable_threshold()) * 100, 22.22, places=2)

    def test_total_per_submitted(self):
        self.assertEqual(core.total_cost_per_submitted(), Fraction(11, 900))

    def test_categories(self):
        self.assertEqual(core.CATEGORIES, 9)


class TestDerived(unittest.TestCase):
    def test_multiplier_at_full_usable(self):
        self.assertEqual(core.effective_multiplier(Fraction(1)), Fraction(11, 9))

    def test_multiplier_at_half_usable(self):
        self.assertEqual(core.effective_multiplier(Fraction(1, 2)), Fraction(22, 9))

    def test_multiplier_at_threshold(self):
        self.assertEqual(core.effective_multiplier(Fraction(2, 9)), Fraction(11, 2))

    def test_cost_per_usable_cents(self):
        self.assertEqual(core.cost_per_usable(Fraction(1, 2)) * 100, Fraction(22, 9))

    def test_parity_advance_screening_tau(self):
        self.assertAlmostEqual(
            core.parity_advance_halvings(Fraction(2, 9)), math.log2(11 / 9), places=12)

    def test_parity_advance_tau_one_is_one_halving(self):
        self.assertAlmostEqual(core.parity_advance_halvings(Fraction(1)), 1.0, places=12)

    def test_screening_break_even(self):
        self.assertFalse(core.screening_pays_off(Fraction(1, 2), Fraction(11, 18)))
        self.assertTrue(core.screening_pays_off(Fraction(1, 2), Fraction(2, 3)))

    def test_unpaid_floor(self):
        self.assertEqual(core.unpaid_floor_per_usable(Fraction(1, 2)), Fraction(1, 225))

    def test_threshold_sensitivity(self):
        # Doubling worker wage halves the threshold; doubling screener
        # wage doubles it.
        self.assertEqual(
            core.threshold_sensitivity(Fraction(4), Fraction(8)), Fraction(1, 9))
        self.assertEqual(
            core.threshold_sensitivity(Fraction(2), Fraction(16)), Fraction(4, 9))

    def test_review_share_to_stall(self):
        self.assertEqual(
            core.review_share_to_stall(Fraction(1, 450), Fraction(1, 100)),
            Fraction(2, 9))

    def test_voting_exponent_sign(self):
        self.assertGreater(core.voting_cost_exponent(Fraction(1, 4)), 0)
        self.assertEqual(core.voting_cost_exponent(Fraction(1, 2)), 0)
        self.assertLess(core.voting_cost_exponent(Fraction(3, 4)), 0)

    def test_voters_for_error_quadratic(self):
        n1 = core.voters_for_error(0.1)
        n2 = core.voters_for_error(0.05)
        self.assertAlmostEqual(n2 / n1, 4.0, places=9)

    def test_invalid_usable_share(self):
        with self.assertRaises(ValueError):
            core.cost_per_usable(Fraction(0))
        with self.assertRaises(ValueError):
            core.cost_per_usable(Fraction(3, 2))


if __name__ == "__main__":
    unittest.main()
