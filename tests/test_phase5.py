"""Phase 5 analysis: parameter selection and row picking.  python -m unittest tests.test_phase5"""
import unittest

import pandas as pd

from scripts.phase5_analysis import pick, wanted_params


class TestPhase5(unittest.TestCase):
    def test_wanted_params(self):
        w = wanted_params("efN=200,efL=64,krev=3,kplus=20", "efl-rule=perfollower,skip-expansion=1")
        self.assertEqual(w["cm"], "efN=200")
        self.assertEqual(w["rnsm_pa"], "efN=200,efL=64,krev=3,kplus=20,efl-rule=perfollower,skip-expansion=1")
        self.assertEqual(w["hnsw_merger"], "lambda=4,alpha=1.05")

    def test_pick_ignores_repeats_and_other_params(self):
        m = pd.DataFrame([
            dict(data_id="d", scenario="R50", method="cm", params="efN=128", seed=100, repeat=0, merge_seconds=1.0),
            dict(data_id="d", scenario="R50", method="cm", params="efN=128", seed=101, repeat=1, merge_seconds=2.0),
            dict(data_id="d", scenario="R50", method="cm", params="efN=64", seed=100, repeat=0, merge_seconds=3.0),
        ])
        self.assertEqual(pick(m, "d", "R50", "cm", "efN=128").merge_seconds, 1.0)
        self.assertIsNone(pick(m, "d", "S50", "cm", "efN=128"))


if __name__ == "__main__":
    unittest.main()
