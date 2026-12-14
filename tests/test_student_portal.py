import unittest
from services.student_portal_service import StudentPortalService


class TestStudentPortal(unittest.TestCase):
    def test_lookup_nonexistent_student(self):
        svc = StudentPortalService()
        res = svc.lookup_results_by_student_code("KHONG_TON_TAI_999")
        self.assertEqual(res, [])


if __name__ == "__main__":
    unittest.main()