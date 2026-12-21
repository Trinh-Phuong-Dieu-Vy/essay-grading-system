import streamlit as st

st.set_page_config(
    page_title="Hệ Thống Kiểm Tra Đạo Văn & Chấm Tự Luận",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 1. CSS LÀM ĐẸP THANH SIDEBAR & MENU ---
st.markdown("""
    <style>
    /* 1. Phông chữ & Nền tổng thể sạch sẽ */
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    /* 2. Tiêu đề chính các trang có gạch chân nhấn màu */
    h1 {
        color: #0F172A !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em;
        padding-bottom: 10px;
        border-bottom: 2px solid #E2E8F0;
        margin-bottom: 18px !important;
    }
    /* 3. Nút bấm chính (Primary Button) chuyển sắc & nổi khối */
    button[kind="primary"] {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.55rem 1.25rem !important;
        font-weight: 600 !important;
        box-shadow: 0 4px 10px rgba(37, 99, 235, 0.25) !important;
        transition: all 0.2s ease !important;
    }
    button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.35) !important;
    }
    /* 4. Làm đẹp thanh Tabs ngang */
    button[data-baseweb="tab"] {
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        padding: 10px 18px !important;
        border-radius: 8px 8px 0 0 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #2563EB !important;
        background-color: #EFF6FF !important;
    }
    /* 5. Bảng dữ liệu & Khung viền bo góc mềm mại */
    div[data-testid="stDataFrame"], div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px !important;
        box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04) !important;
        background-color: #FFFFFF;
    }
    /* 6. Giữ nguyên CSS Sidebar đẹp mắt của bạn */
    section[data-testid="stSidebar"] {
        background-color: #F8FAFC;
        border-right: 1px solid #E2E8F0;
    }
    section[data-testid="stSidebar"] [data-testid="stNavSectionHeader"] {
        font-weight: 700;
        color: #1E3A8A;
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 14px;
    }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"] {
        border-radius: 8px;
        margin: 2px 8px;
        padding: 8px 12px;
        transition: all 0.2s ease;
    }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"]:hover {
        background-color: #DBEAFE;
        color: #1D4ED8;
    }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"][aria-current="page"] {
        background: linear-gradient(90deg, #2563EB 0%, #3B82F6 100%);
        color: #FFFFFF !important;
        font-weight: 600;
        box-shadow: 0 3px 8px rgba(37, 99, 235, 0.28);
    }
    section[data-testid="stSidebar"] a[data-testid="stSidebarNavLink"][aria-current="page"] span {
        color: #FFFFFF !important;
    }
    </style>
""", unsafe_allow_html=True)


# --- 3. CẤU HÌNH GOM NHÓM MENU CÓ ICON & TIẾNG VIỆT CÓ DẤU ---
pages = {
    "Tổng Quan": [
        st.Page("pages/0_Trang_Chu.py", title="Trang chủ", icon="🏠", default=True),
        st.Page("pages/1_Tai_Khoan.py", title="Tài khoản giảng viên", icon="👤"),
        st.Page("pages/10_Thong_Ke_Dashboard.py", title="Thống kê Dashboard", icon="📊"),
    ],
    "Quản Lý Đề & Bài Làm": [
        st.Page("pages/2_Dot_Cham.py", title="Đợt chấm & Môn học", icon="📚"),
        st.Page("pages/3_De_Va_Dap_An.py", title="Đề thi & Đáp án mẫu", icon="📝"),
        st.Page("pages/19_Nhan_Ban_De_Thi.py", title="Nhân bản đề thi & Rubric", icon="📋"),
        st.Page("pages/4_Thang_Diem.py", title="Cấu hình thang điểm", icon="⚖️"),
        st.Page("pages/5_Nop_Bai_Hang_Loat.py", title="Nộp bài hàng loạt", icon="📤"),
        st.Page("pages/20_Nhan_Dien_OCR.py", title="Nhận diện ảnh & PDF (OCR)", icon="📷"),
    ],
    "Chấm Điểm & Đạo Văn": [
        st.Page("pages/7_Kiem_Tra_Dau_Vao.py", title="Kiểm tra file đầu vào", icon="🛡️"),
        st.Page("pages/6_Doi_Chieu_Chi_Tiet.py", title="Đối chiếu đạo văn", icon="🔍"),
        st.Page("pages/11_Nguong_Canh_Bao.py", title="Ngưỡng cảnh báo đạo văn", icon="🚨"),
        st.Page("pages/12_Bieu_Do_Heatmap.py", title="Biểu đồ nhiệt Heatmap", icon="🔥"),
        st.Page("pages/8_Chi_Tiet_Cham_Diem.py", title="Chấm điểm tự động", icon="✍️"),
        st.Page("pages/15_Chinh_Sua_Diem.py", title="Chỉnh sửa điểm thủ công", icon="✏️"),
        st.Page("pages/21_Xu_Ly_Phuc_Khao.py", title="Xử lý yêu cầu phúc khảo", icon="⚖️"),
        st.Page("pages/22_Phan_Tich_Lo_Hong.py", title="Phân tích lỗ hổng kiến thức", icon="📊"),
        st.Page("pages/9_Lich_Su_Tra_Cuu.py", title="Lịch sử tra cứu", icon="🕒"),
        st.Page("pages/18_Doi_Chieu_Lien_Ky.py", title="Đối chiếu đạo văn liên kỳ", icon="🕰️"),
    ],
    "Báo Cáo & Hệ Thống": [
        st.Page("pages/10_Gui_Email_Ket_Qua.py", title="Gửi Email kết quả", icon="📧"),
        st.Page("pages/11_Xuat_Bao_Cao.py", title="Xuất bảng điểm", icon="📥"),
        st.Page("pages/13_Xuat_Du_Lieu_Dot_Cham.py", title="Xuất dữ liệu đợt chấm", icon="📦"),
        st.Page("pages/14_Kiem_Tra_Phan_Quyen.py", title="Kiểm tra phân quyền", icon="🔐"),
        st.Page("pages/24_Dong_Bo_LMS.py", title="Đồng bộ dữ liệu LMS", icon="🔄"),
        st.Page("pages/23_Sao_Luu_Du_Lieu.py", title="Sao lưu & Khôi phục dữ liệu", icon="💾"),
        st.Page("pages/25_Nhat_Ky_He_Thong.py", title="Nhật ký hệ thống (Audit Log)", icon="📜"),
        st.Page("pages/15_Kiem_Thu_Hieu_Nang.py", title="Kiểm thử & Hiệu năng", icon="⚡"),
    ],
    "Dành Cho Sinh Viên": [
        st.Page("pages/16_Cong_Sinh_Vien.py", title="Cổng tra cứu sinh viên", icon="🎓"),
        st.Page("pages/17_Gui_Phuc_Khao.py", title="Gửi yêu cầu phúc khảo", icon="📩"),
    ]
}

pg = st.navigation(pages, position="top")
pg.run()