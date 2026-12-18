import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.backup_service import BackupService

st.title("💾 Sao Lưu & Khôi Phục Cơ Sở Dữ Liệu")
svc = BackupService()

tab1, tab2 = st.tabs(["1️⃣ Tạo bản sao lưu (Backup)", "2️⃣ Kiểm tra & Khôi phục (Restore)"])

with tab1:
    st.write("Xuất toàn bộ dữ liệu các bảng cốt lõi ra định dạng JSON an toàn.")
    if st.button("📦 Tạo gói sao lưu ngay", type="primary"):
        json_str = svc.export_database_json()
        st.download_button("⬇️ Tải xuống file Backup (.json)", data=json_str, file_name="backup_grading_system.json", mime="application/json")
        st.success("✅ Đã đóng gói dữ liệu sao lưu thành công!")
