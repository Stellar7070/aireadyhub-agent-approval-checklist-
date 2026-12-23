import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from checklist import build


class BuildTests(unittest.TestCase):
    def test_medium_includes_base_and_escalation(self):
        out = build("lead follow-up drafts", "medium", "Office manager")
        self.assertIn("Human approval", out)
        self.assertIn("Escalation path", out)
        self.assertIn("aireadyhub.tech", out)

    def test_high_adds_kill_switch(self):
        self.assertIn("Kill switch", build("invoice sends", "high", "Owner"))

    def test_low_omits_high_gates(self):
        self.assertNotIn("Kill switch", build("internal summaries", "low", "Owner"))


if __name__ == "__main__":
    unittest.main()
