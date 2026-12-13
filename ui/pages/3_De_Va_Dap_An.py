import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.file_parser import extract_text_from_docx
from services.assignment_service import AssignmentService
from services.submission_service import SubmissionService
from database.db_helper import DbHelper

<<<<<<< HEAD
#st.set_page_config(page_title="Tải Đề Thi, Đáp Án & Bài Làm", page_icon="📝", layout="wide")
=======
st.set_page_config(page_title="Tải Đề Thi, Đáp Án & Bài Làm", page_icon="📝", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("📝 Quản Lý & Tải Lên Đề Thi, Đáp Án Mẫu, Bài Làm Sinh Viên")

assign_service = AssignmentService()
sub_service = SubmissionService()

def read_uploaded_text(uploaded_file):
    if uploaded_file is None:
        return ""
    if uploaded_file.name.lower().endswith(".txt"):
        return uploaded_file.read().decode("utf-8", errors="ignore")
    return extract_text_from_docx(uploaded_file)

def load_courses():
    try:
        conn = DbHelper().get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, course_code, course_name FROM courses")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Exception:
        return []

tab1, tab2 = st.tabs(["1️⃣ Tải lên Đề thi & Đáp án mẫu", "2️⃣ Tải lên Bài làm của sinh viên"])

# ================= TAB 1: ĐỀ THI & ĐÁP ÁN MẪU =================
with tab1:
    courses = load_courses()
    course_options = {f"{c['course_code']} - {c['course_name']}": c["id"] for c in courses}

    if not course_options:
        st.info("💡 Chưa có đợt chấm nào trong DB. Đang dùng tạm Mã đợt chấm = 1.")
        selected_course_id = 1
    else:
        selected_label = st.selectbox("Chọn Đợt chấm / Môn học:", list(course_options.keys()))
        selected_course_id = course_options[selected_label]

    title = st.text_input("Tiêu đề bài kiểm tra / đề thi:", placeholder="VD: Kiểm tra giữa kỳ - Đề 01")

    input_method = st.radio(
        "Chọn hình thức nhập nội dung:",
        ["Tải lên file (.docx, .txt)", "Nhập văn bản trực tiếp"],
        horizontal=True
    )

    question_text = ""
    sample_answer = ""

    if input_method == "Tải lên file (.docx, .txt)":
        col1, col2 = st.columns(2)
        with col1:
            q_file = st.file_uploader("1. Tải file Đề bài (.docx, .txt)", type=["docx", "txt"], key="q_upload")
            if q_file:
                question_text = read_uploaded_text(q_file)
                st.text_area("Xem trước nội dung đề bài:", question_text, height=200, key="q_preview")
        with col2:
            a_file = st.file_uploader("2. Tải file Đáp án mẫu (.docx, .txt)", type=["docx", "txt"], key="a_upload")
            if a_file:
                sample_answer = read_uploaded_text(a_file)
                st.text_area("Xem trước nội dung đáp án mẫu:", sample_answer, height=200, key="a_preview")
    else:
        col1, col2 = st.columns(2)
        with col1:
            question_text = st.text_area("Nhập nội dung Đề bài:", height=220)
        with col2:
            sample_answer = st.text_area("Nhập nội dung Đáp án mẫu:", height=220)

    if st.button("💾 Lưu Đề bài & Đáp án mẫu", type="primary"):
        if not title.strip() or not question_text.strip() or not sample_answer.strip():
            st.error("⚠️ Vui lòng điền đầy đủ Tiêu đề, Đề bài và Đáp án mẫu!")
        else:
            try:
                new_id = assign_service.create_assignment(selected_course_id, title.strip(), question_text.strip(), sample_answer.strip())
                st.success(f"✅ Đã lưu thành công Đề bài & Đáp án mẫu (ID = {new_id}). Bạn có thể chuyển sang Tab 2 để tải bài làm sinh viên!")
            except Exception as e:
                st.error(f"❌ Lỗi lưu dữ liệu: {e}")

    st.divider()
    st.subheader("📚 Danh sách Đề bài & Đáp án mẫu đã tải lên")
    try:
        assignments = assign_service.get_all_assignments()
        if assignments:
            for item in assignments:
                with st.expander(f"#{item['id']} - {item['title']}"):
                    c1, c2 = st.columns(2)
                    c1.markdown("**Đề bài:**")
                    c1.write(item["question_text"])
                    c2.markdown("**Đáp án mẫu:**")
                    c2.write(item["sample_answer"])
        else:
            st.caption("Chưa có đề bài nào được lưu.")
    except Exception as e:
        st.warning(f"Không thể tải danh sách: {e}")

# ================= TAB 2: TẢI LÊN BÀI LÀM SINH VIÊN =================
with tab2:
    assignments = assign_service.get_all_assignments()
    if not assignments:
        st.warning("⚠️ Chưa có đề bài nào trong hệ thống. Vui lòng tạo ở Tab 1 trước!")
    else:
        options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
        selected = st.selectbox("Chọn đề bài tương ứng để nộp bài:", list(options.keys()), key="sub_assign_select")
        assignment_id = options[selected]

        st.info("💡 Quy ước đặt tên file: `MaSV_HoTen.docx` (VD: `22T102001_NguyenVanA.docx`)")
        uploaded_files = st.file_uploader(
            "Chọn nhiều file bài làm (.docx, .txt) cùng lúc:",
            type=["docx", "txt"],
            accept_multiple_files=True,
            key="sub_files_upload"
        )

        if uploaded_files and st.button(f"🚀 Tải lên {len(uploaded_files)} bài làm", type="primary"):
            progress = st.progress(0)
            for idx, f in enumerate(uploaded_files):
                base_name = f.name.rsplit(".", 1)[0]
                parts = base_name.split("_", 1)
                student_code = parts[0]
                student_name = parts[1] if len(parts) > 1 else "Chưa rõ tên"

                content = read_uploaded_text(f)
                sub_service.save_submission(assignment_id, student_code, student_name, f.name, content)
                progress.progress((idx + 1) / len(uploaded_files))
            st.success(f"✅ Đã tải lên và trích xuất thành công {len(uploaded_files)} bài làm!")

        st.divider()
        st.subheader("📋 Danh Sách Bài Làm Đã Nộp")
        subs = sub_service.get_submissions(assignment_id)
        if subs:
            st.dataframe(subs, use_container_width=True)
        else:
            st.caption("Chưa có bài làm nào được tải lên cho đề bài này.")