# Hệ Thống Kiểm Tra Đạo Văn Và Chấm Điểm Tự Luận Tự Động

## Giới thiệu

- Nhóm: 04
- Đề tài: Hệ thống Kiểm tra Đạo văn và Chấm điểm Tự luận Tự động
- Mô tả: Phần mềm hỗ trợ giảng viên tự động hóa quy trình kiểm tra sao chép bài làm và chấm điểm tự luận theo thang điểm (Rubric). Hệ thống phục vụ giảng viên và sinh viên các môn học tự luận, giải quyết tình trạng chấm thủ công tốn thời gian và thiếu nhất quán. Các chức năng chính gồm: quản lý đợt chấm/đề thi, nhận diện văn bản từ PDF/ảnh (OCR), phát hiện đạo văn nội bộ và liên kỳ (Heatmap), chấm điểm tự động kèm giải thích, cổng tra cứu/phúc khảo cho sinh viên, đồng bộ LMS và nhật ký giám sát (Audit Log).
- Công nghệ: Python 3.8+, Streamlit, MySQL, python-docx, pypdf, Pillow, pandas, openpyxl, reportlab
- Link Jira: https://vyveovon2007.atlassian.net/jira/software/projects/SCRUM/boards/1

## Cài đặt và chạy

1. Yêu cầu: Python 3.8 trở lên, MySQL Server (XAMPP)
2. Cài thư viện: `pip install -r requirements.txt`
3. Tạo cơ sở dữ liệu: Tạo database tên `plagiarism_grading` trên phpMyAdmin và chạy toàn bộ script trong file `database/schema.sql`
4. Chạy chương trình: `streamlit run ui/app.py`
5. Tài khoản dùng thử: Đăng ký trực tiếp tại trang **Tài khoản giảng viên** trên giao diện ứng dụng (hoặc dùng dữ liệu mẫu trong thư mục `sample_data/`)

## Thành viên

| Mã SV | Họ và tên | GitHub | Email commit | Vai trò |
|---|---|---|---|---|
| 25S1020117 | Trịnh Phương Diệu Vy | Trinh-Phuong-Dieu-Vy | vyveovon2007@gmail.com | Nhóm trưởng |
| 25S1020031 | Tăng Thị Thúy Hằng | thuyhang72883-svg | thuyhang72883@gmail.com | Thành viên |
| 25S1020048 | Nguyễn Đăng Thanh Huyền | thanhhuyn106-pixel | thanhhuyn106@gmail.com | Thành viên |
| 25S1020026 | Trần Thị Quỳnh Giao | tranquynhgiao007-blip | Tranquynhgiao007@gmail.com, tranquynhgiao007@gmail.com | Thành viên |
| 25S1020083 | Võ Thị Lam Phương | Lamphuong211 | vothilamphuong.tn210107@gmail.com | Thành viên |
| 25S1020034 | Nguyễn Thị Thanh Hiền | Thanhhien07-th | ntthanhien07@gmail.com | Thành viên |

## Phân công và đóng góp

| Mã SV | Họ và tên | Nhiệm vụ chính | PR tiêu biểu | Đóng góp (%) |
|---|---|---|---|---|
| 25S1020117 | Trịnh Phương Diệu Vy | Thiết kế kiến trúc 4 tầng, CSDL, lõi đối chiếu đạo văn, nhận diện OCR, kiểm thử E2E & tích hợp (SCRUM-5, 19, 20, 31, 42, 43) | #29, #35, #41 | 100 |
| 25S1020031 | Tăng Thị Thúy Hằng | Thiết kế giao diện Dashboard, quản lý đề thi, cổng tra cứu SV & phân tích lỗ hổng (SCRUM-16, 24, 28, 33, 38, 45) | #34, #37, #44 | 85 |
| 25S1020048 | Nguyễn Đăng Thanh Huyền | Xây dựng tầng dữ liệu, xuất báo cáo, gửi đơn phúc khảo & đồng bộ LMS (SCRUM-13, 18, 25, 34, 39, 47) | #26, #36, #46 | 85 |
| 25S1020026 | Trần Thị Quỳnh Giao | Nộp bài hàng loạt, kiểm tra đầu vào, đối chiếu đạo văn liên kỳ & sao lưu CSDL (SCRUM-14, 26, 29, 35, 40, 46) | #30, #38, #42 | 80 |
| 25S1020083 | Võ Thị Lam Phương | Thiết lập Rubric, giải thích điểm chi tiết, sửa điểm thủ công & duyệt phúc khảo (SCRUM-15, 17, 22, 32, 37, 44) | #25, #39, #45 | 80 |
| 25S1020034 | Nguyễn Thị Thanh Hiền | Đăng ký/đăng nhập phân quyền, biểu đồ Heatmap, nhân bản đề, Audit Log & Unit Test (SCRUM-12, 27, 30, 36, 41, 48) | #33, #40, #43 | 80 |

Ghi chú: Không có.