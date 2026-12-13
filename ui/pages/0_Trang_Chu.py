import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from database.db_helper import DbHelper

# --- CSS CHO CÁC THẺ METRIC & BANNER ---
st.markdown("""
    <style>
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 18px 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    .hero-banner {
        background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%);
        padding: 28px 32px;
        border-radius: 14px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.18);
    }
    .hero-banner h1 { color: white !important; margin: 0 0 8px 0; font-size: 1.9rem; }
    .hero-banner p { color: #DBEAFE; margin: 0; font-size: 1.05rem; }
    </style>
""", unsafe_allow_html=True)

def get_quick_stats():
    stats = {"courses": 0, "assignments": 0, "submissions": 0, "graded": 0}
    try:
        conn = DbHelper().get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM courses")
        stats["courses"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM assignments")
        stats["assignments"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM submissions")
        stats["submissions"] = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM grading_results")
        stats["graded"] = cursor.fetchone()[0]
        cursor.close()
        conn.close()
    except Exception:
        pass
    return stats

# --- BANNER CHÀO MỪNG ---
st.markdown("""
    <div class="hero-banner">
        <h1>🎓 Hệ Thống Kiểm Tra Đạo Văn & Chấm Điểm Tự Luận Tự Động</h1>
        <p>Nền tảng hỗ trợ giảng viên quản lý đợt chấm, phát hiện trùng lặp thông minh và chấm điểm tự động theo Rubric.</p>
    </div>
""", unsafe_allow_html=True)

# --- TRẠNG THÁI ĐĂNG NHẬP ---
if "user_id" in st.session_state:
    user_name = st.session_state.get("user_name", "Giảng viên")
    st.success(f"👋 Xin chào **{user_name}**! Hệ thống đã sẵn sàng làm việc.")
else:
    st.warning("⚠️ Bạn chưa đăng nhập. Vui lòng chọn mục **Tài khoản giảng viên** ở thanh menu bên trái để đăng nhập.")

st.write("")

# --- 4 THẺ THỐNG KÊ NHANH ---
stats = get_quick_stats()
c1, c2, c3, c4 = st.columns(4)
c1.metric("📚 Đợt Chấm / Môn Học", f"{stats['courses']} đợt")
c2.metric("📄 Đề Thi & Đáp Án", f"{stats['assignments']} đề")
c3.metric("📥 Tổng Bài Làm Đã Nộp", f"{stats['submissions']} bài")
c4.metric("✅ Bài Đã Chấm Tự Động", f"{stats['graded']} bài")

st.divider()

# --- HƯỚNG DẪN QUY TRÌNH ---
st.subheader("🚀 Quy Trình Vận Hành Nhanh")
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### Bước 1: Thiết Lập Dữ Liệu")
        st.write("Tạo đợt chấm môn học, tải lên đề thi, đáp án mẫu và cấu hình thang điểm chi tiết (Rubric).")

with col2:
    with st.container(border=True):
        st.markdown("### Bước 2: Nộp & Đối Chiếu")
        st.write("Tải lên hàng loạt bài làm của sinh viên (.docx/.txt), kiểm tra lỗi đầu vào và quét tỷ lệ đạo văn.")

with col3:
    with st.container(border=True):
        st.markdown("### Bước 3: Chấm Điểm & Báo Cáo")
        st.write("Chấm điểm tự động từng ý, xem biểu đồ thống kê, gửi email thông báo và xuất bảng điểm.")