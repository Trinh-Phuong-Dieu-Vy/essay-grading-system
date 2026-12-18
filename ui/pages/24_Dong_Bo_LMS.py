import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.lms_service import LMSService

st.title("🔄 Đồng Bộ Dữ Liệu Với Hệ Thống Đào Tạo (LMS / Moodle)")
assign_svc = AssignmentService()
lms_svc = LMSService()

tab1, tab2 = st.tabs(["1️⃣ Nhập danh sách SV từ LMS", "2️⃣ Xuất bảng điểm chuẩn LMS"])

with tab1:
    st.caption("File CSV cần có 2 cột tiêu đề: `student_code`, `student_name`")
    lms_file = st.file_uploader("Tải lên danh sách sinh viên xuất từ LMS (.csv):", type=["csv"])
    if lms_file:
        try:
            df_sv = lms_svc.parse_lms_student_list(lms_file)
            st.success(f"✅ Đã đọc thành công {len(df_sv)} sinh viên từ file LMS!")
            st.dataframe(df_sv, use_container_width=True)
        except Exception as e:
            st.error(f"❌ Lỗi định dạng file: {e}")