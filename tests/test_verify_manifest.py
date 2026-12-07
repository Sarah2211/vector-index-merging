import tempfile
import unittest
from pathlib import Path

from scripts.graph_manifest import sha256
from scripts.verify_manifest import check


class VerifyManifestTests(unittest.TestCase):
    def test_ok_mismatch_missing(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "a").mkdir()
            g = d / "a/graph_level0.csr"
            g.write_bytes(b"abc")
            h = sha256(g)[:16]
            m = d / "MANIFEST.md"
            m.write_text("| path | MiB | sha256 | dataset | partition | method | tag | M | efC | entry |\n|---|---|---|---|---|---|---|---|---|---|\n"
                         f"| a/graph_level0.csr | 0.0 | {h} | sift1m | R50 | cm | t | 16 | 200 | 0 |\n"
                         f"| b/graph_level0.csr | 0.0 | {h} | sift1m | S50 | cm | t | 16 | 200 | 0 |\n")
            self.assertEqual(check(m, root=d), [("a/graph_level0.csr", "OK"), ("b/graph_level0.csr", "MISSING")])
            g.write_bytes(b"abd")
            self.assertEqual(check(m, only={"sift1m/R50"}, root=d), [("a/graph_level0.csr", "MISMATCH")])


if __name__ == "__main__":
    unittest.main()
