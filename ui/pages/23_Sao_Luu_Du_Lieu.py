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

    
with tab2:
    up_file = st.file_uploader("Tải lên file sao lưu (.json) để kiểm tra và khôi phục:", type=["json"])
    if up_file:
        try:
            content = up_file.read().decode("utf-8")
            summary = svc.validate_backup_payload(content)
            st.success("✅ File sao lưu hợp lệ! Thống kê bản ghi trong file:")
            st.json(summary)
        except Exception as e:
            st.error(f"❌ Lỗi file sao lưu: {e}")
