import unittest
from mplex.report import markdown

class ReportTests(unittest.TestCase):
    def test_report_has_summary_and_warning(self):
        rows = [
            {"test": "VPN test", "status": "PASS", "details": {"ok": True}, "duration_ms": 1},
            {"test": "Recovery test", "status": "FAIL", "details": {"ok": False}, "duration_ms": 2}
        ]
        text = markdown(rows, evidence="UNIT TEST")
        self.assertIn("Passed: 1", text)
        self.assertIn("Failed: 1", text)
        self.assertIn("does not prove MPLS label correctness", text)

if __name__ == "__main__":
    unittest.main()
