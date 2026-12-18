import io
import unittest
from services.lms_service import LMSService


class TestLMSService(unittest.TestCase):
    def test_parse_valid_lms_csv(self):
        svc = LMSService()
        csv_buf = io.StringIO("student_code,student_name\nSV01,Nguyen Van A\n")
        df = svc.parse_lms_student_list(csv_buf)
        self.assertEqual(len(df), 1)


if __name__ == "__main__":
    unittest.main()