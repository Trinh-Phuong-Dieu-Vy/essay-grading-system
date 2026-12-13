from typing import Tuple 
import re
from docx import Document

class ValidationService:
    def validate_filename(self, filename: str) -> Tuple[bool, str]:
        if not filename.lower().endswith(".docx"):
            return False, "Sai định dạng: Chỉ chấp nhận file .docx"
        pattern = r"^[A-Za-z0-9]+_[A-Za-zÀ-ỹ\s]+\.docx$"
        if not re.match(pattern, filename):
            return False, "Sai quy ước tên file: Phải có dạng MaSV_HoTen.docx (VD: 21T102001_NguyenVanA.docx)"
        return True, "Tên file hợp lệ"

    def validate_docx_content(self, file_obj) -> Tuple[bool, str]:
        try:
            doc = Document(file_obj)
            text = "\n".join([p.text.strip() for p in doc.paragraphs if p.text.strip()])
            if len(text) < 10:
                return False, "Nội dung file quá ngắn hoặc bị trống (< 10 ký tự)"
            return True, "Nội dung hợp lệ"
        except Exception as e:
            return False, f"File bị lỗi cấu trúc không thể đọc: {str(e)}"
