# BÁO CÁO TỔNG KẾT DỰ ÁN PHÁT TRIỂN PHẦN MỀM THEO QUY TRÌNH AGILE/SCRUM

**Môn học:** Công nghệ Phần mềm  
**Tên dự án:** Hệ thống Kiểm tra Đạo văn và Chấm điểm Tự luận Tự động  
**Kho mã nguồn (GitHub):** https://github.com/Trinh-Phuong-Dieu-Vy/essay-grading-system  
**Công cụ quản lý tiến độ:** Atlassian Jira (`SCRUM Sprint 1` – `SCRUM Sprint 5`)  

---

## 1. Giới thiệu bài toán & Mục tiêu dự án
* **Bài toán thực tế:** Việc chấm bài tự luận số lượng lớn và kiểm tra sao chép thủ công giữa các sinh viên tốn nhiều thời gian, dễ sai sót và thiếu tính nhất quán.
* **Mục tiêu hệ thống:** Xây dựng nền tảng Web hỗ trợ giảng viên quản lý đợt chấm, nhập đề thi và thang điểm (Rubric), tiếp nhận bài làm đa định dạng (`.docx`, `.txt`, `.pdf`, ảnh chụp OCR), tự động phát hiện trùng lặp (nội bộ và liên kỳ), chấm điểm gợi ý theo từng ý, đồng thời cung cấp cổng tra cứu và phúc khảo minh bạch cho sinh viên.

---

## 2. Phân công nhân sự & Đánh giá tỷ lệ đóng góp cá nhân (`tylecanhan`)
Nhóm gồm **6 thành viên** làm việc xuyên suốt **5 Sprints**, phân chia đều khối lượng công việc và mã nguồn qua các nhánh tính năng (`feature/SCRUM-xx`):

| STT | Họ và Tên | Mã Sinh Viên | Vai trò & Nhiệm vụ kỹ thuật thực tế (Khớp 100% Jira) | Danh sách thẻ SCRUM phụ trách | Tỷ lệ đóng góp đề xuất |
| :---: | :--- | :---: | :--- | :---: | :---: |
| **1** | **Trịnh Phương Diệu Vy** | `25S1020117` | **Nhóm trưởng (PO / Scrum Master):** Thiết kế kiến trúc 4 tầng, quản lý CSDL & điều hướng chính (`ui/app.py`), tích hợp nhận diện ảnh & PDF (OCR), kiểm thử tích hợp toàn luồng (E2E) & quản trị cấu hình hệ thống. | Các thẻ khởi tạo nền tảng + `SCRUM-42`, `SCRUM-43` & các Subtasks tích hợp | **100%** *(Hoàn thành vượt mức)* |
| **2** | **Tăng Thị Thúy Hằng** | `25S1020031` | **Phát triển Giao diện & Cổng Sinh viên:** Thiết kế giao diện Dashboard thống kê, quản lý đợt chấm/đề thi, cấu hình ngưỡng cảnh báo, cổng tra cứu sinh viên & phân tích lỗ hổng kiến thức. | `SCRUM-16, 24, 28, 33, 38, 45` (+ Subtasks) | **100%** *(Hoàn thành đầy đủ)* |
| **3** | **Nguyễn Đăng Thanh Huyền** | `25S1020048` | **Phát triển CSDL, Báo cáo & Đồng bộ LMS:** Xây dựng tầng dữ liệu (`models/`, `database/`), xuất báo cáo Excel/CSV/PDF, gửi yêu cầu phúc khảo cho sinh viên & đồng bộ dữ liệu chuẩn LMS. | `SCRUM-13, 18, 25, 34, 39, 47` (+ Subtasks) | **100%** *(Hoàn thành đầy đủ)* |
| **4** | **Trần Thị Quỳnh Giao** | `25S1020026` | **Xử lý Dữ liệu, Đạo văn & Sao lưu:** Nộp bài hàng loạt, kiểm tra định dạng file đầu vào, đối chiếu đạo văn nội bộ & liên kỳ, sao lưu và khôi phục cơ sở dữ liệu. | `SCRUM-14, 26, 29, 35, 40, 46` (+ Subtasks) | **100%** *(Hoàn thành đầy đủ)* |
| **5** | **Võ Thị Lam Phương** | `25S1020083` | **Chấm điểm & Xử lý Phúc khảo:** Thiết lập thang điểm Rubric, giải thích chi tiết điểm từng ý, chỉnh sửa điểm thủ công & giảng viên quản lý/duyệt đơn phúc khảo. | `SCRUM-15, 17, 22, 32, 37, 44` (+ Subtasks) | **100%** *(Hoàn thành đầy đủ)* |
| **6** | **Nguyễn Thị Thanh Hiền** | `25S1020034` | **Bảo mật, Nhân bản đề & Giám sát (QA):** Đăng ký/đăng nhập phân quyền (`auth_guard`), biểu đồ nhiệt Heatmap, nhân bản đề thi & Rubric, nhật ký hoạt động (Audit Log) & kiểm thử tự động (`tests/`). | `SCRUM-12, 27, 30, 36, 41, 48` (+ Subtasks) | **100%** *(Hoàn thành đầy đủ)* |

---

## 3. Kiến trúc hệ thống & Công nghệ áp dụng
Hệ thống được tổ chức theo mô hình **Kiến trúc 4 tầng (Layered Architecture)** giúp tách biệt rõ ràng giữa giao diện, nghiệp vụ và dữ liệu:

```text
essay-grading-system/
├── database/          # Tầng Dữ liệu: schema.sql (9 bảng MySQL) & db_helper.py
├── services/          # Tầng Nghiệp vụ: Tách biệt toàn bộ thuật toán OCR, Đạo văn, Chấm điểm, LMS, Audit...
├── ui/                # Tầng Giao diện: app.py (điều hướng st.navigation) & 25 trang chức năng trong pages/
├── utils/             # Tiện ích bảo mật: auth_guard.py (kiểm soát phiên & phân quyền)
├── tests/             # Tầng Kiểm thử: Bộ kiểm thử đơn vị (unittest) & kiểm thử tích hợp toàn luồng (E2E)
├── sample_data/       # Bộ dữ liệu chuẩn phục vụ kiểm thử và nghiệm thu trực tiếp
└── docs/              # Tài liệu đặc tả chức năng và báo cáo tổng kết dự án
```

* **Công nghệ cốt lõi:** Python 3.x, Streamlit, MySQL (`mysql-connector-python`), `python-docx`, `pypdf`, `Pillow`, `pandas`, `openpyxl`, `reportlab`, `concurrent.futures` (xử lý đa luồng).
* **Cơ sở dữ liệu (9 bảng chuẩn hóa):** `users`, `courses`, `assignments`, `rubrics`, `submissions`, `plagiarism_results`, `grading_results`, `appeal_requests`, `audit_logs`.

---

## 4. Kết quả thực hiện qua 5 Sprints (Sprint Review)
Toàn bộ **48 User Stories** và các thẻ con kỹ thuật (**Subtasks**) đã hoàn thành **100%** đúng tiến độ:
* **Sprint 1 (Nền tảng cốt lõi):** Đăng ký/đăng nhập phân quyền; quản lý đợt chấm/môn học; tạo đề thi & đáp án mẫu; cấu hình thang điểm Rubric; nộp bài làm cơ bản.
* **Sprint 2 (Lõi Đạo văn & Chấm tự động):** Nộp bài hàng loạt `.docx`/`.txt`; đối chiếu đạo văn chi tiết; chấm điểm tự động kèm giải thích từng ý theo từ khóa; lưu lịch sử tra cứu.
* **Sprint 3 (Trực quan hóa & Báo cáo):** Dashboard thống kê tổng quan; biểu đồ ma trận nhiệt (Heatmap); tùy chỉnh ngưỡng cảnh báo; gửi email kết quả hàng loạt (SMTP); xuất báo cáo Excel/CSV/PDF chuẩn tiếng Việt.
* **Sprint 4 (Cổng Sinh viên & Tối ưu hiệu năng):** Cổng tra cứu kết quả cá nhân; sinh viên gửi đơn phúc khảo; giảng viên sửa điểm thủ công; đối chiếu đạo văn liên kỳ; nhân bản đề thi & Rubric; kiểm thử E2E và tối ưu tốc độ đa luồng (`ThreadPoolExecutor`).
* **Sprint 5 (Mở rộng & Vận hành thực tế):** Nhận diện văn bản từ file PDF và ảnh chụp (OCR); giảng viên duyệt & phản hồi phúc khảo; phân tích lỗ hổng kiến thức lớp học; đồng bộ danh sách & bảng điểm chuẩn LMS; nhật ký hệ thống (Audit Log); sao lưu & khôi phục dữ liệu JSON.

---

## 5. Đánh giá quy trình làm việc nhóm (Sprint Retrospective)
* **Ưu điểm đạt được:**
  * Tuân thủ nghiêm ngặt quy trình **Feature Branch Workflow** trên GitHub: mỗi tính năng phát triển trên nhánh `feature/SCRUM-xx` riêng, vượt qua kiểm thử `unittest` mới tạo Pull Request để Nhóm trưởng kiểm tra và hợp nhất vào `main`.
  * Ở các tính năng phức tạp và giai đoạn mở rộng (Sprint 5), nhóm chủ động chia nhỏ đầu việc thành các **Subtasks** kỹ thuật trên Jira gắn liền với từng bước commit trên GitHub, giúp theo dõi tiến độ minh bạch và phân bổ công việc đồng đều cho cả 6 thành viên.
* **Vấn đề kỹ thuật đã giải quyết:**
  * Xử lý triệt để xung đột mã nguồn (Merge Conflict) ở file điều hướng trung tâm `ui/app.py` thông qua quy ước phân nhóm menu và loại bỏ gọi trùng lặp `st.set_page_config()`.
  * Tối ưu hóa `requirements.txt` loại bỏ ràng buộc phiên bản cứng và bổ sung cơ chế dự phòng (`try...except`) cho các thư viện hiển thị biểu đồ để hệ thống chạy ổn định trên nhiều phiên bản Python khác nhau.

---

## 6. Hướng dẫn cài đặt & Kiểm thử nhanh với `sample_data/`
1. **Cài đặt thư viện:** `pip install -r requirements.txt`
2. **Nạp CSDL:** Khởi động MySQL (XAMPP), tạo database `plagiarism_grading` và chạy script trong `database/schema.sql`.
3. **Khởi chạy ứng dụng:** `streamlit run ui/app.py`
4. **Kiểm thử nhanh:** Sử dụng bộ 6 file chuẩn trong thư mục **`sample_data/`** (gồm đề thi mẫu `1_De_Thi_Va_Dap_An_Mau.docx`, 3 bài làm `.docx` có sẵn kịch bản đạo văn/điểm thấp, ảnh chụp `22T102004_Bai_Chup_OCR.png` và file `Danh_Sach_SV_Chuan_LMS.csv`) để trải nghiệm khép kín toàn bộ chức năng.