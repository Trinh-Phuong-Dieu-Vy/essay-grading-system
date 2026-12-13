import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.cross_term_plagiarism_service import CrossTermPlagiarismService

st.title("🕰️ Đối Chiếu Đạo Văn Với Kho Bài Làm Các Kỳ Trước")

assign_service = AssignmentService()
cross_service = CrossTermPlagiarismService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected = st.selectbox("Chọn đề thi hiện tại cần quét chéo:", list(options.keys()))
threshold = st.slider("Ngưỡng cảnh báo trùng lặp với bài cũ (%):", 20.0, 100.0, 40.0, 5.0)

if st.button("🔍 Quét đối chiếu kho bài cũ", type="primary"):
    results = cross_service.check_against_past_submissions(options[selected], threshold)
    if results:
        st.error(f"⚠️ Phát hiện {len(results)} cặp bài làm có dấu hiệu sao chép từ các đợt chấm trước!")
        st.dataframe(results, use_container_width=True)
    else:
        st.success("✅ Không phát hiện bài làm nào sao chép từ kho lưu trữ các kỳ trước.")