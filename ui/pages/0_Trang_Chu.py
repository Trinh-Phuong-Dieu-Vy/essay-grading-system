import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
import pandas as pd
from database.db_helper import DbHelper

# --- 1. CSS NÂNG CẤP THẨM MỸ CHUYÊN NGHIỆP ---
st.markdown("""
    <style>
    /* Nâng cấp 4 thẻ KPI */
    div[data-testid="stMetric"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%);
        border: 1px solid #E2E8F0;
        border-top: 4px solid #2563EB;
        padding: 18px 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
        transition: all 0.25s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.12);
        border-color: #93C5FD;
    }
    /* Banner chính hiện đại */
    .hero-box {
        background: linear-gradient(120deg, #1E3A8A 0%, #2563EB 55%, #0284C7 100%);
        padding: 32px 36px;
        border-radius: 16px;
        color: white;
        margin-bottom: 22px;
        box-shadow: 0 10px 25px rgba(37, 99, 235, 0.22);
        position: relative;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    .hero-box h1 {
        color: #FFFFFF !important;
        margin: 0 0 8px 0;
        font-size: 2rem;
        font-weight: 700;
    }
    .hero-box p {
        color: #E0F2FE;
        margin: 0;
        font-size: 1.05rem;
        line-height: 1.5;
    }
    </style>
""", unsafe_allow_html=True)

# --- 2. TRUY VẤN DỮ LIỆU THỰC TẾ TỪ DATABASE ---
def get_dashboard_overview():
    stats = {"courses": 0, "assignments": 0, "submissions": 0, "graded": 0, "appeals": 0}
    recent_subs = []
    try:
        conn = DbHelper().get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT COUNT(*) AS c FROM courses")
        stats["courses"] = cursor.fetchone()["c"]
        cursor.execute("SELECT COUNT(*) AS c FROM assignments")
        stats["assignments"] = cursor.fetchone()["c"]
        cursor.execute("SELECT COUNT(*) AS c FROM submissions")
        stats["submissions"] = cursor.fetchone()["c"]
        cursor.execute("SELECT COUNT(*) AS c FROM grading_results")
        stats["graded"] = cursor.fetchone()["c"]
        cursor.execute("SELECT COUNT(*) AS c FROM appeal_requests WHERE status = 'pending'")
        stats["appeals"] = cursor.fetchone()["c"]

        cursor.execute("""
            SELECT s.student_code AS 'MSSV', s.student_name AS 'Họ và Tên',
                   a.title AS 'Đề Thi', COALESCE(g.total_score, 0) AS 'Điểm'
            FROM submissions s
            JOIN assignments a ON s.assignment_id = a.id
                       LEFT JOIN grading_results g ON s.id = g.submission_id
            ORDER BY s.id DESC LIMIT 5
        """)
        recent_subs = cursor.fetchall()
        cursor.close()
        conn.close()
    except Exception:
        pass
    return stats, recent_subs

# --- 3. BANNER CHÀO MỪNG ---
st.markdown("""
    <div class="hero-box">
        <h1>🎓 Hệ Thống Kiểm Tra Đạo Văn & Chấm Điểm Tự Luận</h1>
        <p>Giải pháp toàn diện hỗ trợ giảng viên quản lý đợt chấm, nhận diện OCR, phát hiện trùng lặp đa tầng và chấm điểm thông minh theo Rubric.</p>
    </div>
""", unsafe_allow_html=True)

# --- 4. THANH TRẠNG THÁI & THÔNG BÁO NHANH ---
stats, recent_subs = get_dashboard_overview()
col_status, col_alert = st.columns([2, 1])

with col_status:
    if "user_id" in st.session_state:
        st.success(f"👋 Xin chào giảng viên **{st.session_state.get('user_name', 'Admin')}**! Phiên làm việc đang hoạt động.")
    else:
        st.info("💡 Chế độ xem tổng quan: Vui lòng vào **Tài khoản giảng viên** để đăng nhập và mở khóa toàn bộ quyền thao tác.")

with col_alert:
    if stats["appeals"] > 0:
        st.warning(f"📩 Có **{stats['appeals']} đơn phúc khảo** đang chờ duyệt!")
    else:
        st.success("✅ Không có đơn phúc khảo tồn đọng.")

# --- 5. BỐN THẺ THỐNG KÊ KPI ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("📚 Đợt Chấm / Môn Học", f"{stats['courses']} đợt", delta="Đang hoạt động")
c2.metric("📝 Đề Thi & Đáp Án", f"{stats['assignments']} đề", delta="Sẵn sàng chấm")
c3.metric("📥 Tổng Bài Đã Nộp", f"{stats['submissions']} bài", delta="Đa định dạng")
c4.metric("✅ Bài Đã Chấm Điểm", f"{stats['graded']} bài", delta=f"{round(stats['graded']/stats['submissions']*100) if stats['submissions'] else 0}% hoàn tất")

st.write("")

# --- 6. QUY TRÌNH VẬN HÀNH NHANH CÓ NÚT BẤM TRỰC TIẾP ---
st.subheader("🚀 Lối Tắt Vận Hành Nhanh")
q1, q2, q3 = st.columns(3)

with q1:
    with st.container(border=True):
        st.markdown("#### 1️⃣ Thiết Lập Đề & Rubric")
        st.caption("Tạo đợt chấm môn học, soạn đề thi, đáp án mẫu và cấu hình thang điểm chi tiết.")
        st.page_link("pages/2_Dot_Cham.py", label="Mở Quản lý Đợt chấm →", icon="📚")

with q2:
    with st.container(border=True):
        st.markdown("#### 2️⃣ Nộp Bài & Quét Đạo Văn")
        st.caption("Tải lên bài làm (.docx, .pdf, ảnh OCR) và đối chiếu tỷ lệ trùng lặp toàn hệ thống.")
        st.page_link("pages/5_Nop_Bai_Hang_Loat.py", label="Nộp bài hàng loạt →", icon="📤")

with q3:
    with st.container(border=True):
        st.markdown("#### 3️⃣ Chấm Điểm & Báo Cáo")
        st.caption("Chấm điểm tự động từng ý, xem biểu đồ phổ điểm và xuất bảng điểm chuẩn LMS.")
        st.page_link("pages/8_Chi_Tiet_Cham_Diem.py", label="Vào Chấm điểm tự động →", icon="✍️")

st.divider()

# --- 7. BẢNG DỮ LIỆU & BIỂU ĐỒ TỔNG QUAN TRỰC QUAN ---
left_col, right_col = st.columns([1.3, 1])

with left_col:
    st.subheader("🕒 5 Bài Nộp Gần Nhất")
    if recent_subs:
        st.dataframe(recent_subs, use_container_width=True, hide_index=True)
    else:
        st.caption("Chưa có dữ liệu bài nộp gần đây.")

with right_col:
    st.subheader("📊 Tỷ Lệ Xử Lý Dữ Liệu")
    chart_df = pd.DataFrame({
        "Hạng mục": ["Đề thi", "Bài nộp", "Đã chấm"],
        "Số lượng": [stats["assignments"], stats["submissions"], stats["graded"]]
    }).set_index("Hạng mục")
    st.bar_chart(chart_df, color="#2563EB", height=220)