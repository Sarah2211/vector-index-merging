"""Tests for the helpers added for the fill runs: run tags used by phase7_all (must match src.plan2 / fill_jobs)
and the per-dataset target recalls of phase6_analysis."""
import unittest

from scripts.fill_jobs import tag as fill_tag
from scripts.phase6_analysis import TARGETS
from scripts.phase7_all import tagp


class TestFinalScripts(unittest.TestCase):
    def test_tag_matches_fill_jobs(self):
        for p in ("efN=128", "efN=128,efL=64,krev=5,kplus=20", "", "lambda=4,alpha=1.05"):
            self.assertEqual(tagp(p, 0), fill_tag(p, 100, 0))
            self.assertEqual(tagp(p, 1), fill_tag(p, 100, 1))

    def test_targets_match_phase2(self):
        self.assertEqual(set(TARGETS), {"sift1m", "deep1m", "gist1m", "glove100"})
        self.assertEqual(TARGETS["sift1m"], ("95", "99"))   # unchanged for the SIFT outputs
        self.assertEqual(TARGETS["gist1m"][0], "90")        # Phase 2 target recall of GIST


if __name__ == "__main__":
    unittest.main()
