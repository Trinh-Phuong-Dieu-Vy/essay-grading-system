import unittest
from services.appeal_service import AppealService

class TestAppealService(unittest.TestCase):
    def test_empty_reason_raises_error(self):
        svc = AppealService()
        with self.assertRaises(ValueError):
            svc.submit_appeal(1, "22T102001", "   ")


if __name__ == "__main__":
    unittest.main()