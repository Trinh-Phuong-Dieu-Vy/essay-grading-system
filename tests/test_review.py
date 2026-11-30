import unittest
from services.review_service import ReviewService

class TestReview(unittest.TestCase):
    def test_service_init(self):
        sv = ReviewService()
        self.assertIsNotNone(sv.db)