import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.course_service import CourseService
from services.export_batch_service import ExportBatchService

st.set_page_config(page_title="Xuất Dữ Liệu Đợt Chấm", page_icon="📦", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

st.title("📦 Xuất Toàn Bộ Dữ Liệu Đợt Chấm")

course_service = CourseService()
export_service = ExportBatchService()

lecturer_id = st.session_state.get("user_id", 1)
courses = course_service.get_courses(lecturer_id)

if not courses:
    st.warning("Chưa có đợt chấm nào.")
    st.stop()

options = {f"[{c['course_code']}] {c['course_name']}": c["id"] for c in courses}
selected = st.selectbox("Chọn Đợt chấm cần xuất toàn bộ dữ liệu:", list(options.keys()))

df = export_service.get_batch_data(options[selected])
if df.empty:
    st.info("Đợt chấm này chưa có dữ liệu bài làm.")
else:
    st.dataframe(df, use_container_width=True)
    csv_data = export_service.to_csv_bytes(df)
    st.download_button(
        label="⬇ Tải xuống Toàn bộ dữ liệu (.CSV)",
        data=csv_data,
        file_name=f"du_lieu_dot_cham_{options[selected]}.csv",
        mime="text/csv",
        type="primary",
    )