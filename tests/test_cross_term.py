import unittest
from services.cross_term_plagiarism_service import CrossTermPlagiarismService


class TestCrossTermPlagiarism(unittest.TestCase):
    def test_scan_returns_list(self):
        svc = CrossTermPlagiarismService()
        res = svc.check_against_past_submissions(1, 50.0)
        self.assertIsInstance(res, list)


if __name__ == "__main__":
    unittest.main()