import unittest
from services.dashboard_service import DashboardService


class TestDashboard(unittest.TestCase):
    def test_dashboard_init(self):
        sv = DashboardService()
        self.assertIsNotNone(sv.db)