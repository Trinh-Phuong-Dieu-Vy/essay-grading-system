from pypdf import PdfReader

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