import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.student_portal_service import StudentPortalService

st.title("Cổng Tra Cứu Kết Quả Thi Dành Cho Sinh Viên")

portal_service = StudentPortalService()
student_code = st.text_input(
    "Nhập Mã số sinh viên (MSSV) để tra cứu:",
    placeholder="VD: 22T102001",
)

if st.button("Tra cứu kết quả", type="primary") and student_code.strip():
    results = portal_service.lookup_results_by_student_code(student_code)
    if not results:
        st.warning("Không tìm thấy dữ liệu bài làm nào ứng với Mã sinh viên này.")
    else:
        st.success(
            f"Xin chào **{results[0]['student_name']}** ({results[0]['student_code']})! "
            f"Tìm thấy {len(results)} bài thi:"
        )
        for item in results:
            with st.container(border=True):
                st.subheader(f"[{item['course_code']}] {item['assignment_title']}")
                c1, c2 = st.columns(2)
                score = item["total_score"] if item["total_score"] is not None else "Đang chấm"
                c1.metric("Điểm tổng kết", f"{score} / 10")

                # Lấy tỷ lệ đạo văn linh hoạt theo tên cột trong DB
                plag_val = (
                    item.get("plagiarism_rate")
                    if item.get("plagiarism_rate") is not None
                    else item.get("similarity_score")
                    if item.get("similarity_score") is not None
                    else 0.0
                )
                c2.metric("Tỷ lệ trùng lặp (Đạo văn)", f"{plag_val} %")

                comment = item.get("lecturer_comment") or "Chưa có nhận xét chi tiết."
                st.info(f"**Nhận xét của giảng viên:** {comment}")