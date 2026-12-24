# Dự án: Hệ thống Kiểm tra đạo văn và Chấm điểm tự luận tự động

## 1. Giới thiệu đề tài
Hệ thống hỗ trợ giảng viên tải lên bài làm tự luận và đáp án mẫu, tự động chuẩn hóa văn bản tiếng Việt, phát hiện tỷ lệ trùng lặp (đạo văn) và gợi ý chấm điểm tự luận dựa trên độ tương đồng ngữ nghĩa.

## 2. Công nghệ & Kiến trúc hệ thống
- **Ngôn ngữ & Backend:** Python 3.x
- **Cơ sở dữ liệu:** MySQL
- **Kiến trúc:** Layered Architecture (4 tầng: `ui/`, `services/`, `models/`, `database/`)

## 3. Danh sách thành viên nhóm (6 thành viên)

| STT | Họ và Tên | Mã Sinh Viên | Vai trò / Phụ trách chính | Tài khoản GitHub |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Trịnh Phương Diệu Vy | 25S1020117 | Nhóm trưởng – Quản lý dự án & Lõi AI/CSDL | @Trinh-Phuong-Dieu-Vy |
| 2 | Tăng Thị Thúy Hằng | 25S1020031 | Kiến trúc hệ thống & Giao diện (`ui/`) | @thuyhang72883-svg |
| 3 | Nguyễn Đăng Thanh Huyền | 25S1020048 | Xử lý Model & Dữ liệu (`models/`, `database/`) | @thanhhuyn106-pixel |
| 4 | Trần Thị Quỳnh Giao | 25S1020026 | Xử lý tải lên & đọc dữ liệu file hàng loạt `.docx`, `.pdf`, `.txt` (`services/`) | @tranquynhgiao007-blip |
| 5 | Võ Thị Lam Phương | 25S1020083 | Thiết lập thang điểm, trọng số từ khóa & giải thích chi tiết điểm (`services/`) | @Lamphuong211 |
| 6 | Nguyễn Thị Thanh Hiền | 25S1020034 | Đăng ký, đăng nhập, quản lý tài khoản & Kiểm thử (`tests/`) | @Thanhhien07-th |
## 4. Các chức năng chính của hệ thống (Hoàn thiện qua 5 Sprint)
* **Quản lý Tài khoản & Phân quyền:** Đăng ký, đăng nhập giảng viên/sinh viên, kiểm soát phiên truy cập (`auth_guard`).
* **Quản lý Đợt chấm & Đề thi:** Tạo môn học/đợt chấm, tải lên hoặc nhập trực tiếp đề thi, đáp án mẫu, nhân bản đề thi & Rubric từ kỳ cũ.
* **Cấu hình Thang điểm (Rubric):** Thiết lập tiêu chí chấm, trọng số từ khóa và thang điểm chi tiết.
* **Nộp bài đa định dạng & OCR:** Nộp hàng loạt file `.docx`, `.txt`, kiểm tra lỗi file đầu vào, trích xuất văn bản từ file `.pdf` và ảnh chụp bài làm (OCR).
* **Phát hiện Đạo văn thông minh:** Đối chiếu nội bộ giữa các bài làm, đối chiếu chéo với kho bài làm kỳ trước, tùy chỉnh ngưỡng cảnh báo và vẽ biểu đồ ma trận nhiệt (Heatmap).
* **Chấm điểm Tự động & Thủ công:** Chấm điểm tự động theo độ tương đồng ngữ nghĩa, hỗ trợ giảng viên hiệu chỉnh điểm số và nhận xét thủ công.
* **Cổng Sinh viên & Phúc khảo:** Sinh viên tra cứu điểm số, báo cáo đạo văn cá nhân và gửi đơn phúc khảo; giảng viên duyệt và phản hồi phúc khảo trực tiếp.
* **Báo cáo, Thống kê & Vận hành:** Dashboard trực quan, phân tích lỗ hổng kiến thức lớp học, gửi email kết quả hàng loạt, đồng bộ định dạng LMS, nhật ký hoạt động (Audit Log) và sao lưu/khôi phục dữ liệu.

## 5. Hướng dẫn cài đặt và khởi chạy
1. **Cài đặt thư viện cần thiết:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Khởi tạo Cơ sở dữ liệu MySQL:**
   * Khởi động Apache và MySQL trên XAMPP.
   * Tạo database `plagiarism_grading` trên phpMyAdmin và chạy toàn bộ script trong file `database/schema.sql`.
3. **Chạy ứng dụng Web:**
   ```bash
   streamlit run ui/app.py
   ```

## 6. Hướng dẫn kiểm thử nhanh với dữ liệu mẫu (`sample_data/`)
Thư mục `sample_data/` đã chuẩn bị sẵn bộ dữ liệu chuẩn để giảng viên trải nghiệm toàn bộ luồng nghiệp vụ:
1. **Tạo đề thi:** Vào mục **Đề thi & Đáp án mẫu**, tải lên file `1_De_Thi_Va_Dap_An_Mau.docx`.
2. **Nộp bài & Quét đạo văn:** Vào mục **Nộp bài hàng loạt**, chọn cùng lúc 3 file `.docx` (`22T102001` đến `22T102003`), sau đó kiểm tra kết quả cảnh báo trùng lặp tại **Biểu đồ nhiệt Heatmap** và điểm số tại **Chấm điểm tự động**.
3. **Kiểm thử OCR:** Vào mục **Nhận diện ảnh & PDF (OCR)**, tải lên ảnh `22T102004_Bai_Chup_OCR.png`.
4. **Kiểm thử đồng bộ LMS:** Vào mục **Đồng bộ dữ liệu LMS**, tải lên file `Danh_Sach_SV_Chuan_LMS.csv`.

## 7. Tài liệu báo cáo tổng kết dự án
* Chi tiết phân công từng Sprint, đánh giá tỷ lệ đóng góp cá nhân và tổng kết quy trình Scrum xem tại: [Báo Cáo Tổng Kết Dự Án](docs/Bao_Cao_Tong_Ket_Du_An.md)