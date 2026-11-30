import unittest
from services.history_service import HistoryService

class TestHistory(unittest.TestCase):
    def test_history_init(self):
        sv = HistoryService()
        self.assertIsNotNone(sv.db)
