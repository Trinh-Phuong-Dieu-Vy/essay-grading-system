import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from utils.auth_guard import check_page_access

st.set_page_config(
    page_title="Kiểm Tra Phân Quyền",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ Kiểm Tra Trạng Thái & Phân Quyền Hệ Thống")

ok, msg = check_page_access(st.session_state)
if ok:
    st.success(f"✅ Trạng thái phiên làm việc: {msg} (User ID: {st.session_state.get('user_id')})")
else:
    st.error(f"⛔ Cảnh báo bảo mật: {msg}")

st.subheader("Bảng kiểm soát trạng thái truy cập các trang chức năng")
pages = [
    "1_Tai_Khoan.py",
    "2_Dot_Cham.py",
    "3_De_Va_Dap_An.py",
    "10_Gui_Email_Ket_Qua.py",
    "11_Nguong_Canh_Bao.py",
    "12_Bieu_Do_Heatmap.py",
    "13_Xuat_Du_Lieu_Dot_Cham.py",
]

status_list = [
    {
        "Trang chức năng": p,
        "Yêu cầu đăng nhập": "Bắt buộc",
        "Trạng thái hiện tại": "Cho phép" if ok else "Chặn truy cập",
    }
    for p in pages
]

st.table(status_list)