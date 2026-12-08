import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.threshold_service import ThresholdService

st.set_page_config(
    page_title="Ngưỡng Cảnh Báo Đạo Văn",
    page_icon="⚠️",
    layout="wide",
)

st.title("Tùy Chỉnh Ngưỡng Cảnh Báo Đạo Văn")

assign_service = AssignmentService()
thresh_service = ThresholdService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a for a in assignments}
selected_label = st.selectbox("Chọn đề thi cần cấu hình:", list(options.keys()))
current_assign = options[selected_label]

current_val = float(current_assign.get("plagiarism_threshold") or 50.0)
current_val = max(0.0, min(100.0, current_val))

new_threshold = st.slider(
    "Chọn ngưỡng tỷ lệ trùng lặp cảnh báo (%):",
    min_value=0.0,
    max_value=100.0,
    value=current_val,
    step=5.0,
)

if st.button("Lưu cấu hình ngưỡng cảnh báo", type="primary"):
    updated = thresh_service.update_threshold(current_assign["id"], new_threshold)
    if updated:
        st.success(f"Đã cập nhật ngưỡng cảnh báo đạo văn thành {new_threshold}%!")
    else:
        st.warning("Không tìm thấy đề thi để cập nhật hoặc giá trị không đổi.")

st.divider()
st.subheader(f"Danh sách bài làm vượt ngưỡng >= {new_threshold}%")

flagged = thresh_service.get_flagged_submissions(current_assign["id"], new_threshold)
if flagged:
    st.dataframe(flagged, use_container_width=True)
else:
    st.info("Không có bài làm nào vượt quá ngưỡng cảnh báo hiện tại.")