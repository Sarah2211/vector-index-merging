import unittest

from scripts.phase6_rounds import feasible_rounds


class D6Tests(unittest.TestCase):
    def test_feasible_rounds(self):
        self.assertEqual(feasible_rounds(1_000_000, 500_000, 50_000, 15), 10)  # SIFT: spec asks 15, only 10 fit
        self.assertEqual(feasible_rounds(1_000_000, 500_000, 50_000, 5), 5)
        self.assertEqual(feasible_rounds(1_250_000, 500_000, 50_000, 15), 15)


if __name__ == "__main__":
    unittest.main()
