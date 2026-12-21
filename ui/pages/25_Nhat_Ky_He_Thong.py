import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.audit_service import AuditService

st.title("📜 Nhật Ký Hoạt Động Hệ Thống (Audit Log)")
svc = AuditService()

with st.expander("➕ Ghi nhận thử một sự kiện kiểm thử", expanded=False):
    act = st.text_input("Tên hành động:", value="Kiểm tra hệ thống")
    det = st.text_input("Chi tiết:", value="Quản trị viên rà soát nhật ký")
    if st.button("Ghi Log"):
        svc.log_action(st.session_state.get("user_name", "Admin"), act, det)
        st.success("✅ Đã ghi nhận vào nhật ký!")

logs = svc.get_logs()
if not logs:
    st.info("Chưa có lịch sử hoạt động nào được ghi nhận.")
else:
    keyword = st.text_input("🔍 Lọc nhanh nhật ký theo tên người dùng hoặc hành động:", placeholder="Nhập từ khóa...")
    if keyword.strip():
        kw = keyword.strip().lower()
        logs = [l for l in logs if kw in str(l.get("user_name", "")).lower() or kw in str(l.get("action", "")).lower()]
    st.dataframe(logs, use_container_width=True)