import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.appeal_manage_service import AppealManageService

st.title("⚖️ Quản Lý & Xử Lý Yêu Cầu Phúc Khảo")
svc = AppealManageService()
appeals = svc.get_all_appeals()

if not appeals:
    st.info("Hiện chưa có yêu cầu phúc khảo nào từ sinh viên.")
    st.stop()

st.dataframe(appeals, use_container_width=True)
st.divider()
st.subheader("Xử lý chi tiết đơn phúc khảo")
options = {f"Đơn #{a['id']} - {a['student_code']} ({a['student_name']}) - {a['assignment_title']}": a for a in appeals}
selected = options[st.selectbox("Chọn đơn cần giải quyết:", list(options.keys()))]

with st.container(border=True):
    st.write(f"**Lý do sinh viên trình bày:** {selected['reason']}")
    decision = st.selectbox("Quyết định xử lý:", ["approved", "rejected"], format_func=lambda x: "✅ Chấp nhận điều chỉnh điểm" if x == "approved" else "❌ Từ chối (Giữ nguyên điểm)")
    new_score = st.number_input("Điểm sau phúc khảo:", min_value=0.0, max_value=10.0, value=float(selected["total_score"] or 0.0), step=0.25)
    reply = st.text_area("Nội dung phản hồi cho sinh viên:", value=selected["lecturer_reply"] or "")

    if st.button("💾 Xác nhận & Lưu kết quả phúc khảo", type="primary"):
        svc.resolve_appeal(selected["id"], selected["submission_id"], decision, new_score, reply)
        st.success("✅ Đã cập nhật kết quả xử lý phúc khảo thành công!")