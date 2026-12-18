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