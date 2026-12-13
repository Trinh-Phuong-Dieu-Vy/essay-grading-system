import unittest
import pandas as pd
from services.export_batch_service import ExportBatchService


class TestExportBatchService(unittest.TestCase):
    def test_csv_conversion(self):
        svc = ExportBatchService()
        df = pd.DataFrame([{"Mã SV": "SV01", "Điểm": 9.0}])
        csv_bytes = svc.to_csv_bytes(df)
        self.assertIn(b"SV01", csv_bytes)


if __name__ == "__main__":
    unittest.main()