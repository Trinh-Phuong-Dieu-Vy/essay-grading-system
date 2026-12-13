import unittest
from utils.auth_guard import check_page_access

class TestAuthGuard(unittest.TestCase):
    def test_unauthenticated_blocked(self):
        ok, _ = check_page_access({})
        self.assertFalse(ok)

    def test_authenticated_allowed(self):
        ok, _ = check_page_access({"user_id": 1, "role": "lecturer"})
        self.assertTrue(ok)

    def test_invalid_role_blocked(self):
        ok, _ = check_page_access({"user_id": 2, "role": "student"})
        self.assertFalse(ok)

if __name__ == "__main__":
    unittest.main()