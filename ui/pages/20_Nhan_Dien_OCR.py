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
if uploaded_file:
    if uploaded_file.name.lower().endswith(".pdf"):
        extracted = ocr_svc.extract_text_from_pdf(uploaded_file)
    else:
        st.image(uploaded_file, caption="Ảnh bài làm đã tải lên", width=350)
        extracted = ocr_svc.extract_text_from_image(uploaded_file)

    final_text = st.text_area(
        "5. Nội dung văn bản nhận diện được (Có thể hiệu chỉnh lại trước khi lưu):",
        value=extracted,
        height=220
    )

    if st.button("💾 Lưu bài làm đã nhận diện vào hệ thống", type="primary"):
        if not student_code.strip() or not student_name.strip() or not final_text.strip():
            st.error("⚠️ Vui lòng nhập đầy đủ MSSV, Họ tên và đảm bảo nội dung không trống!")
        else:
            sub_svc.save_submission(assignment_id, student_code.strip(), student_name.strip(), uploaded_file.name, final_text.strip())
            st.success(f"✅ Đã lưu thành công bài làm của sinh viên {student_name} ({student_code})!")