import time
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from database.db_helper import DbHelper

class PerformanceService:
    def __init__(self):
        self.db = DbHelper()

    def benchmark_batch_plagiarism(self, texts: list, max_workers: int = 4):
        """Đo tốc độ đối chiếu đạo văn hàng loạt bằng xử lý đa luồng (Multithreading)."""
        start_time = time.perf_counter()
        n = len(texts)
        results = []

        def compare_pair(idx):
            max_sim = 0.0
            for j in range(n):
                if idx != j:
                    sim = SequenceMatcher(None, texts[idx], texts[j]).ratio()
                    if sim > max_sim:
                        max_sim = sim
            return round(max_sim * 100, 2)

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            results = list(executor.map(compare_pair, range(n)))

        elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)
        return {
            "total_files": n,
            "elapsed_ms": elapsed_ms,
            "avg_per_file_ms": round(elapsed_ms / n, 2) if n > 0 else 0,
            "scores": results
        }

    def check_system_health(self):
        """Kiểm tra kết nối Database và toàn bộ các bảng cốt lõi."""
        required_tables = [
            "users", "courses", "assignments", "rubrics",
            "submissions", "plagiarism_results", "grading_results", "appeal_requests"
        ]
        status = {}
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SHOW TABLES")
            existing = {row[0].lower() for row in cursor.fetchall()}
            for tbl in required_tables:
                status[tbl] = "✅ Sẵn sàng" if tbl in existing else "❌ Thiếu bảng"
            cursor.close()
            conn.close()
        except Exception as e:
            return False, {"Database Connection": f"❌ Lỗi: {e}"}
        return True, status