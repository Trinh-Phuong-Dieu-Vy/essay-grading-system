import unittest
import pandas as pd
from services.analytics_service import AnalyticsService


class TestAnalyticsService(unittest.TestCase):
    def test_recommendations_low_score(self):
        svc = AnalyticsService()
        df = pd.DataFrame([{"total_score": 4.0}, {"total_score": 8.0}])
        tips = svc.generate_study_recommendations(df)
        self.assertTrue(len(tips) >= 2)


if __name__ == "__main__":
    unittest.main()