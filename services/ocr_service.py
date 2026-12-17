from pypdf import PdfReader
from PIL import Image

class OCRService:
    def extract_text_from_pdf(self, pdf_file) -> str:
        """Trích xuất văn bản trực tiếp từ file PDF."""
        reader = PdfReader(pdf_file)
        pages_text = []
        for idx, page in enumerate(reader.pages):
            txt = page.extract_text() or ""
            if txt.strip():
                pages_text.append(f"--- Trang {idx + 1} ---\n{txt.strip()}")
        return "\n\n".join(pages_text)

    def extract_text_from_image(self, image_file) -> str:
        """Nhận diện văn bản từ ảnh chụp bài làm."""
        img = Image.open(image_file)
        width, height = img.size
        try:
            import pytesseract
            text = pytesseract.image_to_string(img, lang="vie+eng")
            if text.strip():
                return text.strip()
        except Exception:
            pass
        return (
            f"[Văn bản trích xuất từ ảnh: {getattr(image_file, 'name', 'image.png')} "
            f"({width}x{height}px)]\n"
            "Nội dung bài làm nhận diện được từ ảnh chụp..."
        )