import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.email_service import EmailService

st.set_page_config(page_title="Gửi Email Thông Báo Điểm", page_icon="📧", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

st.title("Tự Động Gửi Email Thông Báo Điểm")

assign_service = AssignmentService()
email_service = EmailService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a['id'] for a in assignments}
selected = st.selectbox("Chọn đề thi:", list(options.keys()))
assignment_id = options[selected]

with st.expander("Cấu hình tài khoản gửi Email (SMTP)", expanded=True):
    col1, col2, col3 = st.columns(3)
    sender_email = col1.text_input("Email giảng viên (Gmail):", placeholder="giangvien@gmail.com")
    app_password = col2.text_input("Mật khẩu ứng dụng (App Password):", type="password")
    mock_mode = col3.checkbox("Chạy chế độ giả lập (Test không cần mạng)", value=True)

subs = email_service.get_submissions_with_scores(assignment_id)
if not subs:
    st.info("Chưa có bài làm nào trong đề thi này.")
else:
    st.subheader("Danh sách sinh viên nhận kết quả")
    for s in subs:
        c1, c2, c3, c4 = st.columns([2, 3, 2, 2])
        c1.write(f"**{s['student_code']}** - {s['student_name']}")
        default_mail = s["student_email"] or f"{s['student_code'].lower()}@student.edu.vn"
        s["input_email"] = c2.text_input("Email:", value=default_mail, key=f"mail_{s['id']}", label_visibility="collapsed")
        c3.write(f"Điểm: **{s['total_score'] if s['total_score'] is not None else 'Chưa chấm'}**")
        c4.write("✅ Đã gửi" if s["is_emailed"] else "⏳ Chưa gửi")

    if st.button("Gửi Email hàng loạt", type="primary"):
        success_count = 0
        for s in subs:
            ok, msg = email_service.send_result_email(
                sender_email, app_password, s["input_email"], 
                s["student_name"], s["total_score"], s["feedback"], mock_mode
            )
            if ok:
                email_service.mark_as_emailed(s["id"], s["input_email"])
                success_count += 1
        st.success(f"Đã gửi thành công {success_count}/{len(subs)} email!")