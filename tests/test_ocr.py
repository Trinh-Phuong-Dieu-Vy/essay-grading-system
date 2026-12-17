import io
import unittest
from PIL import Image
from services.ocr_service import OCRService

class TestOCRService(unittest.TestCase):
    def test_extract_from_image_buffer(self):
        svc = OCRService()
        img = Image.new("RGB", (200, 100), color="white")
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.name = "test_handwriting.png"
        buf.seek(0)

        text = svc.extract_text_from_image(buf)
        self.assertIn("test_handwriting.png", text)

if __name__ == "__main__":
    unittest.main()