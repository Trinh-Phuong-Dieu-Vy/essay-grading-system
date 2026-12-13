import unittest
from database.db_helper import DbHelper
from services.performance_service import PerformanceService

class TestEndToEndWorkflow(unittest.TestCase):
    def setUp(self):
        self.db = DbHelper()
        self.perf = PerformanceService()

    def test_01_database_tables_ready(self):
        ok, status = self.perf.check_system_health()
        self.assertTrue(ok)
        for table_name, state in status.items():
            self.assertIn("Sẵn sàng", state, f"Bảng {table_name} bị thiếu!")

    def test_02_full_database_flow(self):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            # 1. Lấy user giảng viên đầu tiên để test
            cursor.execute("SELECT id FROM users LIMIT 1")
            user = cursor.fetchone()
            self.assertIsNotNone(user, "Cần có ít nhất 1 tài khoản trong bảng users")
            lecturer_id = user[0]

            # 2. Tạo đợt chấm test
            cursor.execute(
                "INSERT INTO courses (lecturer_id, course_code, course_name) VALUES (%s, %s, %s)",
                (lecturer_id, "TEST_E2E", "Môn Kiểm Thử Tích Hợp")
            )
            course_id = cursor.lastrowid

            # 3. Tạo đề thi & đáp án mẫu
            cursor.execute(
                "INSERT INTO assignments (course_id, title, question_text, sample_answer) VALUES (%s, %s, %s, %s)",
                (course_id, "Đề E2E", "Câu hỏi 1", "Đáp án 1")
            )
            assign_id = cursor.lastrowid

            # 4. Nộp bài làm sinh viên
            cursor.execute(
                "INSERT INTO submissions (assignment_id, student_code, student_name, file_name, extracted_text) VALUES (%s, %s, %s, %s, %s)",
                (assign_id, "SV_E2E", "Sinh Viên Test", "test.docx", "Đáp án 1 của sinh viên")
            )
            sub_id = cursor.lastrowid
            self.assertGreater(sub_id, 0)

            # Dọn dẹp dữ liệu test để không làm bẩn DB thật
            cursor.execute("DELETE FROM courses WHERE id = %s", (course_id,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def test_03_batch_performance(self):
        texts = [f"Nội dung bài làm tự luận mẫu số {i}" for i in range(30)]
        res = self.perf.benchmark_batch_plagiarism(texts, max_workers=4)
        self.assertEqual(res["total_files"], 30)
        self.assertLess(res["elapsed_ms"], 5000)  # Đảm bảo 30 bài chạy dưới 5 giây

if __name__ == "__main__":
    unittest.main()