import unittest
from services.backup_service import BackupService

class TestBackupService(unittest.TestCase):
    def test_validate_invalid_json(self):
        svc = BackupService()
        with self.assertRaises(ValueError):
            svc.validate_backup_payload('{"wrong_key": []}')

if __name__ == "__main__":
    unittest.main()
