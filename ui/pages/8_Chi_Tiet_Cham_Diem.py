import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.review_service import ReviewService

<<<<<<< HEAD
#st.set_page_config(page_title="Chi Tiết & Phúc Khảo Điểm", page_icon="📋", layout="wide")
=======
st.set_page_config(page_title="Chi Tiết & Phúc Khảo Điểm", page_icon="📋", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("📋 Giải Thích Điểm Từng Ý & Chỉnh Sửa Điểm")

assign_sv = AssignmentService()
review_sv = ReviewService()

assignments = assign_sv.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề bài nào.")
    st.stop()

opts = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
assign_id = opts[st.selectbox("Chọn đề bài:", list(opts.keys()))]

graded_list = review_sv.get_graded_submissions(assign_id)
if not graded_list:
    st.info("Chưa có dữ liệu điểm. Hãy chạy chấm điểm tự động trước!")
    st.stop()

stu_opts = {f"{g['student_code']} - {g['student_name']} ({g['total_score']}đ)": g for g in graded_list}
item = stu_opts[st.selectbox("Chọn sinh viên cần xem chi tiết:", list(stu_opts.keys()))]

st.subheader(f"📊 Chi tiết chấm từng ý — {item['student_name']} ({item['student_code']})")
breakdown = json.loads(item["idea_breakdown"])
for idx, b in enumerate(breakdown, 1):
    with st.container(border=True):
        st.markdown(f"**Ý {idx}:** {b['idea_content']}")
        st.write(f"Điểm đạt: **{b['earned_score']} / {b['max_score']}** — *{b['explanation']}*")

st.divider()
st.subheader("✏️ Chỉnh sửa điểm & Nhận xét giảng viên")
with st.form("edit_grade_form"):
    new_score = st.number_input("Điểm tổng kết điều chỉnh:", min_value=0.0, max_value=10.0, value=float(item["total_score"]), step=0.25)
    new_comment = st.text_area("Nhận xét của giảng viên:", value=item["lecturer_comment"] or "")
    if st.form_submit_button("💾 Lưu điều chỉnh điểm", type="primary"):
        review_sv.update_grade(item["grade_id"], new_score, new_comment)
        st.success("✅ Đã cập nhật điểm và nhận xét thành công!")
        st.rerun()