import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.manual_grading_service import ManualGradingService

st.title("✏️ Hiệu Chỉnh Điểm Số & Nhận Xét Thủ Công")

assign_service = AssignmentService()
manual_service = ManualGradingService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected = st.selectbox("Chọn đề thi cần phúc khảo/chỉnh sửa điểm:", list(options.keys()))

rows = manual_service.get_graded_submissions(options[selected])
if not rows:
    st.info("Chưa có bài làm nào cho đề thi này.")
else:
    for r in rows:
        with st.container(border=True):
            c1, c2, c3, c4 = st.columns([2, 1.5, 3.5, 1.5])
            c1.markdown(f"**{r['student_code']}**<br>{r['student_name']}", unsafe_allow_html=True)
            
            cur_score = float(r["total_score"]) if r["total_score"] is not None else 0.0
            new_score = c2.number_input(
                "Điểm (0-10):",
                min_value=0.0,
                max_value=10.0,
                value=cur_score,
                step=0.25,
                key=f"sc_{r['submission_id']}"
            )
            new_comment = c3.text_input(
                "Nhận xét giảng viên:",
                value=r["lecturer_comment"] or "",
                key=f"cm_{r['submission_id']}"
            )
            if c4.button("Lưu", key=f"btn_{r['submission_id']}", type="primary"):
                try:
                    manual_service.update_score_and_comment(r["submission_id"], new_score, new_comment)
                    st.success(f"Đã cập nhật điểm cho {r['student_code']}!")
                except Exception as e:
                    st.error(f"Lỗi: {e}")