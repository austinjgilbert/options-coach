"""Reproduce T001 and T002 max loss, max gain, and breakevens from the ledger."""

from __future__ import annotations

import csv
import sys
import unittest
from pathlib import Path

MATH = Path(__file__).resolve().parents[1]
ROOT = MATH.parent
sys.path.insert(0, str(MATH))

from optionsmath.payoff import position_payoff  # noqa: E402
from optionsmath.probability import terminal_pop  # noqa: E402
from optionsmath.theta import one_day_theta, sqrt_extrinsic_fraction  # noqa: E402


LEDGER = ROOT / "paper-trades" / "ledger.csv"


def _rows() -> dict[str, dict[str, str]]:
    with LEDGER.open(newline="") as handle:
        return {row["trade_id"]: row for row in csv.DictReader(handle)}


class LedgerStructureTests(unittest.TestCase):
    def test_t001_iron_condor(self) -> None:
        row = _rows()["T001"]
        payoff = position_payoff(row["structure"], row["legs"], row["entry_price"], int(row["qty"]))
        self.assertEqual(round(payoff.max_loss, 2), 1442.00)
        self.assertEqual(round(payoff.max_gain, 2), 558.00)
        self.assertEqual(tuple(round(b, 3) for b in payoff.breakevens), (708.605, 741.395))
        self.assertIn("1442.00", row["max_loss"])
        self.assertIn("558.00", row["max_gain"])
        self.assertIn("708.605", row["breakeven"])
        self.assertIn("741.395", row["breakeven"])

    def test_t002_bear_put(self) -> None:
        row = _rows()["T002"]
        payoff = position_payoff(row["structure"], row["legs"], row["entry_price"], int(row["qty"]))
        self.assertEqual(round(payoff.max_loss, 2), 936.00)
        self.assertEqual(round(payoff.max_gain, 2), 1664.00)
        self.assertEqual(tuple(round(b, 2) for b in payoff.breakevens), (80.28,))
        self.assertIn("936.00", row["max_loss"])
        self.assertIn("1664.00", row["max_gain"])
        self.assertIn("80.28", row["breakeven"])

    def test_t001_pop_matches_ledger_method(self) -> None:
        # Inputs are the ones written in T001's pop cell and entry source:
        # SPY 725.48, ATM IV 19.5%, T = 5.2 days, r = q = 0, breakevens.
        pop = terminal_pop(
            "iron_condor",
            spot=725.48,
            t_years=5.2 / 365.0,
            vol=0.195,
            breakevens=(708.605, 741.395),
        )
        self.assertAlmostEqual(pop, 0.67, places=2)
        hotter = terminal_pop(
            "iron_condor",
            spot=725.48,
            t_years=5.2 / 365.0,
            vol=0.22,
            breakevens=(708.605, 741.395),
        )
        self.assertAlmostEqual(hotter, 0.61, places=2)

    def test_sqrt_extrinsic_is_hypothetical_sketch(self) -> None:
        self.assertAlmostEqual(sqrt_extrinsic_fraction(25, 100), 0.5)
        # Hypothetical inputs from the seed research script, not a quote.
        decay = one_day_theta(100.0, 100.0, 30 / 365.0, 0.04, 0.0, 0.20, "C")
        self.assertGreater(decay, 0.0)


if __name__ == "__main__":
    unittest.main()
