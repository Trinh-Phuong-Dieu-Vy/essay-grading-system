import unittest
from services.email_service import EmailService

class TestEmailService(unittest.TestCase):
    def test_mock_send_email(self):
        svc = EmailService()
        ok, msg = svc.send_result_email("gv@gmail.com", "1234", "sv@gmail.com", "Nguyen Van A", 8.5, "Tốt", mock_mode=True)
        self.assertTrue(ok)

if __name__ == "__main__":
    unittest.main()