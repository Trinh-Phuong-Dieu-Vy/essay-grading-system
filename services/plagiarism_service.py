import json
import difflib
from itertools import combinations
from database.db_helper import DbHelper
from services.text_processor import TextProcessor

class PlagiarismService:
    def __init__(self):
        self.db = DbHelper()
        self.processor = TextProcessor()

    # Giữ nguyên hàm cũ để không lỗi Unit Test có sẵn
    def check_plagiarism(self, student_text: str, sample_text: str) -> float:
        s_words = set(self.processor.preprocess_text(student_text))
        sample_words = set(self.processor.preprocess_text(sample_text))
        if not s_words or not sample_words:
            return 0.0
        common = s_words.intersection(sample_words)
        return round((len(common) / len(sample_words)) * 100, 2)

    def find_matched_segments(self, text_1: str, text_2: str) -> list:
        """Tìm các câu/cụm câu giống nhau giữa 2 văn bản để bôi đỏ"""
        sentences_1 = [s.strip() for s in text_1.split(".") if len(s.strip()) > 15]
        sentences_2 = [s.strip() for s in text_2.split(".") if len(s.strip()) > 15]
        matched = []
        for s1 in sentences_1:
            for s2 in sentences_2:
                ratio = difflib.SequenceMatcher(None, s1.lower(), s2.lower()).ratio()
                if ratio >= 0.75 and s1 not in matched:
                    matched.append(s1)
        return matched

    def run_plagiarism_check(self, assignment_id: int) -> int:
        """Quét đạo văn toàn bộ bài làm của 1 đề bài và lưu vào MySQL"""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)

        # Lấy đáp án mẫu và danh sách bài nộp
        cursor.execute("SELECT sample_answer FROM assignments WHERE id = %s", (assignment_id,))
        assign = cursor.fetchone()
        sample_answer = assign["sample_answer"] if assign and assign["sample_answer"] else ""

        cursor.execute("SELECT id, extracted_text FROM submissions WHERE assignment_id = %s", (assignment_id,))
        submissions = cursor.fetchall()

        # Xóa kết quả cũ của đề bài này trước khi quét lại
        cursor.execute("DELETE FROM plagiarism_results WHERE assignment_id = %s", (assignment_id,))
        count = 0

        # 1. So sánh từng sinh viên với Đáp án mẫu
        if sample_answer.strip():
            for sub in submissions:
                rate = self.check_plagiarism(sub["extracted_text"], sample_answer)
                segments = self.find_matched_segments(sub["extracted_text"], sample_answer)
                cursor.execute(
                    """INSERT INTO plagiarism_results 
                       (assignment_id, submission_1_id, submission_2_id, compare_type, similarity_rate, matched_segments)
                       VALUES (%s, %s, NULL, %s, %s, %s)""",
                    (assignment_id, sub["id"], "STUDENT_VS_SAMPLE", rate, json.dumps(segments, ensure_ascii=False))
                )
                count += 1
        # 2. So sánh chéo từng cặp sinh viên với nhau
        for sub1, sub2 in combinations(submissions, 2):
            rate = self.check_plagiarism(sub1["extracted_text"], sub2["extracted_text"])
            segments = self.find_matched_segments(sub1["extracted_text"], sub2["extracted_text"])
            cursor.execute(
                """INSERT INTO plagiarism_results 
                   (assignment_id, submission_1_id, submission_2_id, compare_type, similarity_rate, matched_segments)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (assignment_id, sub1["id"], sub2["id"], "STUDENT_VS_STUDENT", rate, json.dumps(segments, ensure_ascii=False))
            )
            count += 1

        conn.commit()
        cursor.close()
        conn.close()
        return count

    def get_plagiarism_results(self, assignment_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT pr.*, 
                   s1.student_code AS code_1, s1.student_name AS name_1, s1.extracted_text AS text_1,
                   s2.student_code AS code_2, s2.student_name AS name_2, s2.extracted_text AS text_2
            FROM plagiarism_results pr
            JOIN submissions s1 ON pr.submission_1_id = s1.id
            LEFT JOIN submissions s2 ON pr.submission_2_id = s2.id
            WHERE pr.assignment_id = %s
            ORDER BY pr.similarity_rate DESC
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows