import streamlit as st

def check_page_access(session_state: dict):
    """Kiểm tra trạng thái đăng nhập và phân quyền hợp lệ."""
    user_id = session_state.get("user_id")
    role = session_state.get("role", "lecturer")

    if not user_id:
        return False, "Bạn chưa đăng nhập! Vui lòng đăng nhập để truy cập chức năng này."

    if role not in ("lecturer", "admin"):
        return False, "Tài khoản không có quyền truy cập khu vực Giảng viên."

    return True, "Hợp lệ"

def enforce_auth():
    ok, msg = check_page_access(st.session_state)
    if not ok:
        st.error(f"⛔ Truy cập bị từ chối: {msg}")
        st.stop()