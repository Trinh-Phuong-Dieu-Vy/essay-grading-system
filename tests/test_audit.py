import unittest
from services.audit_service import AuditService

class TestAuditService(unittest.TestCase):
    def test_get_logs_returns_list(self):
        svc = AuditService()
        self.assertIsInstance(svc.get_logs(10), list)

if __name__ == "__main__":
    unittest.main()