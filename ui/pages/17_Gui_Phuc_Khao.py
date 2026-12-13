import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from database.db_helper import DbHelper
from services.appeal_service import AppealService

st.title("Gửi Yêu Cầu Phúc Khảo Điểm Thi")

db = DbHelper()
appeal_service = AppealService()


def get_submissions_by_student(code: str):
    conn = db.get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = """
        SELECT
            s.id AS submission_id,
            s.student_code,
            s.student_name,
            a.title AS assignment_title,
            g.total_score
        FROM submissions s
        JOIN assignments a ON s.assignment_id = a.id
        LEFT JOIN grading_results g ON s.id = g.submission_id
        WHERE s.student_code = %s
        ORDER BY s.id DESC
    """
    cursor.execute(sql, (code.strip(),))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


student_code = st.text_input(
    "Nhập Mã số sinh viên (MSSV):",
    placeholder="VD: 22T102001",
)

if student_code.strip():
    subs = get_submissions_by_student(student_code)
    if not subs:
        st.warning("Không tìm thấy bài thi nào của sinh viên này.")
    else:
        with st.container(border=True):
            sub_options = {
                f"#{s['submission_id']} - {s['assignment_title']} (Điểm hiện tại: {s['total_score'] if s['total_score'] is not None else 'Đang chấm'})": s["submission_id"]
                for s in subs
            }
            selected_sub = st.selectbox("Chọn bài thi muốn phúc khảo:", list(sub_options.keys()))
            reason = st.text_area(
                "Trình bày rõ lý do đề nghị phúc khảo:",
                placeholder="VD: Em đã trình bày đủ ý 2 theo đáp án nhưng hệ thống chấm thiếu điểm...",
            )
            if st.button("Gửi đơn phúc khảo", type="primary"):
                if not reason.strip():
                    st.error("Vui lòng nhập lý do phúc khảo!")
                else:
                    appeal_service.submit_appeal(sub_options[selected_sub], student_code, reason)
                    st.success("Đã gửi yêu cầu phúc khảo thành công! Giảng viên sẽ xem xét và phản hồi.")

    st.divider()
    st.subheader("Lịch sử yêu cầu phúc khảo của bạn")
    history = appeal_service.get_appeals_by_student(student_code)
    if history:
        st.dataframe(history, use_container_width=True)
    else:
        st.caption("Bạn chưa gửi yêu cầu phúc khảo nào.")