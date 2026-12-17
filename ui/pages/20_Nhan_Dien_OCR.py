import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.ocr_service import OCRService
from services.assignment_service import AssignmentService
from services.submission_service import SubmissionService

st.title("📷 Nhận Diện Chữ Viết Tay & Trích Xuất File PDF (OCR)")
st.caption("Hỗ trợ chuyển đổi bài làm từ file PDF hoặc ảnh chụp (.png, .jpg) thành văn bản.")

ocr_svc = OCRService()
assign_svc = AssignmentService()
sub_svc = SubmissionService()

assignments = assign_svc.get_all_assignments()
if not assignments:
    st.warning("⚠️ Chưa có đề thi nào trong hệ thống. Vui lòng tạo đề thi trước!")
    st.stop()

assign_opts = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected_assign = st.selectbox("1. Chọn Đề thi cần nộp bài:", list(assign_opts.keys()))
assignment_id = assign_opts[selected_assign]

col1, col2 = st.columns(2)
student_code = col1.text_input("2. Mã số sinh viên (MSSV):", placeholder="VD: 22T102005")
student_name = col2.text_input("3. Họ và tên sinh viên:", placeholder="VD: Trần Thị B")

uploaded_file = st.file_uploader("4. Tải lên file PDF hoặc Ảnh chụp bài làm:", type=["pdf", "png", "jpg", "jpeg"])