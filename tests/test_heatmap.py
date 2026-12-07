import unittest
from services.heatmap_service import HeatmapService


class TestHeatmapService(unittest.TestCase):
    def test_matrix_structure(self):
        svc = HeatmapService()
        df = svc.build_similarity_matrix(1)
        self.assertEqual(df.shape[0], df.shape[1])


if __name__ == "__main__":
    unittest.main()