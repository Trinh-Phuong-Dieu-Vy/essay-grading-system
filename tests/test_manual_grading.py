import unittest
from services.manual_grading_service import ManualGradingService

class TestManualGrading(unittest.TestCase):
    def test_invalid_score_range(self):
        svc = ManualGradingService()
        with self.assertRaises(ValueError):
            svc.update_score_and_comment(1, 12.0, "Quá thang điểm")

if __name__ == "__main__":
    unittest.main()