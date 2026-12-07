import tempfile
import unittest
from pathlib import Path

from scripts.queue import deadline_epoch, may_start


class QueueTests(unittest.TestCase):
    def test_deadline_and_stop_file(self):
        d = deadline_epoch("2026-12-07T02:30:00Z")
        with tempfile.TemporaryDirectory() as t:
            stop = Path(t) / "STOP"
            self.assertTrue(may_start(d - 1, d, stop))
            self.assertFalse(may_start(d + 1, d, stop))
            self.assertTrue(may_start(d + 1, None, stop))
            stop.write_text("x")
            self.assertFalse(may_start(d - 1, d, stop))


if __name__ == "__main__":
    unittest.main()
