import unittest
import pandas as pd
from services.export_service import ExportService


class TestExport(unittest.TestCase):
    def test_to_excel_bytes(self):
        sv = ExportService()
        df = pd.DataFrame([{"MaSV": "21T01", "Diem": 8.5}])
        data = sv.to_excel_bytes(df)
        self.assertTrue(len(data) > 0)

if __name__ == "__main__":
    unittest.main()