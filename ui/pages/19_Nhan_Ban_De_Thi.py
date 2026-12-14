import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.clone_assignment_service import CloneAssignmentService
from services.course_service import CourseService

st.title("📋 Nhân Bản Đề Thi, Đáp Án Mẫu & Thang Điểm (Rubric)")

assign_service = AssignmentService()
course_service = CourseService()
clone_service = CloneAssignmentService()

lecturer_id = st.session_state.get("user_id", 1)
courses = course_service.get_courses(lecturer_id)
assignments = assign_service.get_all_assignments()

if not courses or not assignments:
    st.warning("Cần có sẵn ít nhất 1 Đợt chấm và 1 Đề thi gốc để nhân bản.")
    st.stop()

with st.container(border=True):
    assign_opts = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
    src_assign = st.selectbox("1. Chọn đề thi gốc muốn sao chép:", list(assign_opts.keys()))

    course_opts = {
        f"[{c['course_code']}] {c['course_name']}": c["id"] for c in courses
    }
    target_course = st.selectbox("2. Chọn đợt chấm / môn học đích:", list(course_opts.keys()))

    new_title = st.text_input(
        "3. Nhập tên mới cho đề thi nhân bản:",
        placeholder="VD: Đề thi cuối kỳ (Bản sao HK2)",
    )

    if st.button("Nhân bản ngay", type="primary"):
        if not new_title.strip():
            st.error("Vui lòng nhập tên cho đề thi mới!")
        else:
            new_id, rubric_count = clone_service.clone_assignment_with_rubrics(
                assign_opts[src_assign],
                course_opts[target_course],
                new_title,
            )
            st.success(
                f"✅ Đã nhân bản thành công đề thi mới (ID = {new_id}) kèm {rubric_count} tiêu chí Rubric!"
            )