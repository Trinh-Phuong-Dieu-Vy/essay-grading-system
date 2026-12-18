import unittest
from services.appeal_manage_service import AppealManageService

class TestAppealManage(unittest.TestCase):
    def test_get_all_appeals_returns_list(self):
        svc = AppealManageService()
        self.assertIsInstance(svc.get_all_appeals(), list)

if __name__ == "__main__":
    unittest.main()