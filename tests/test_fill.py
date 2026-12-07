import unittest

from scripts.fill_jobs import tag


class FillJobsTests(unittest.TestCase):
    def test_tag_matches_plan2(self):  # plan2.run: params with '=' and ',' removed/replaced, then _s<seed>_r<repeat>
        self.assertEqual(tag("efN=128,efL=64", 100, 1), "efN128_efL64_s100_r1")
        self.assertEqual(tag("", 100, 0), "default_s100_r0")


if __name__ == "__main__":
    unittest.main()
