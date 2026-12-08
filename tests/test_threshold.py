import unittest
from unittest.mock import MagicMock, patch
from services.threshold_service import ThresholdService


class TestThresholdService(unittest.TestCase):
    def setUp(self):
        self.mock_cursor = MagicMock()
        self.mock_cursor.rowcount = 1
        self.mock_cursor.fetchall.return_value = [
            {
                "student_code": "25S1020001",
                "student_name": "Nguyễn Văn A",
                "similarity_score": 75.5,
            }
        ]

        self.mock_conn = MagicMock()
        self.mock_conn.cursor.return_value = self.mock_cursor

        self.mock_db = MagicMock()
        self.mock_db.get_connection.return_value = self.mock_conn

        with patch("services.threshold_service.DbHelper", return_value=self.mock_db):
            self.svc = ThresholdService()

    def test_invalid_threshold_above_100(self):
        with self.assertRaises(ValueError):
            self.svc.update_threshold(1, 150.0)

    def test_invalid_threshold_below_0(self):
        with self.assertRaises(ValueError):
            self.svc.update_threshold(1, -5.0)

    def test_update_threshold_valid(self):
        result = self.svc.update_threshold(1, 65.0)
        self.assertTrue(result)
        self.mock_cursor.execute.assert_called_once()
        self.mock_conn.commit.assert_called_once()

    def test_get_flagged_submissions(self):
        rows = self.svc.get_flagged_submissions(1, 50.0)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["student_code"], "25S1020001")
        self.mock_cursor.execute.assert_called_once()


if __name__ == "__main__":
    unittest.main()