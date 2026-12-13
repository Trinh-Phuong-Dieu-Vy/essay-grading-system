import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.validation_service import ValidationService

<<<<<<< HEAD
#st.set_page_config(page_title="Kiểm Tra File Đầu Vào", page_icon="🛡️", layout="wide")
=======
st.set_page_config(page_title="Kiểm Tra File Đầu Vào", page_icon="🛡️", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("🛡️ Kiểm Tra Định Dạng & Tính Hợp Lệ File Bài Làm")

validator = ValidationService()
uploaded_files = st.file_uploader("Tải lên các file .docx để kiểm tra trước:", type=["docx"], accept_multiple_files=True)

if uploaded_files:
    for f in uploaded_files:
        ok_name, msg_name = validator.validate_filename(f.name)
        ok_content, msg_content = validator.validate_docx_content(f)
        if ok_name and ok_content:
            st.success(f"✅ **{f.name}**: Đạt chuẩn nộp bài!")
        else:
            st.error(f"❌ **{f.name}**: {msg_name if not ok_name else msg_content}")
