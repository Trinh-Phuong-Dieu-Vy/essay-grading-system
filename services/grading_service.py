import json
from database.db_helper import DbHelper
from services.text_processor import TextProcessor

class GradingService:
    def __init__(self):
        self.db = DbHelper()
        self.processor = TextProcessor()

    # Giữ nguyên hàm cũ để không lỗi Unit Test có sẵn
    def calculate_final_score(self, raw_score: float, plagiarism_rate: float) -> float:
        if plagiarism_rate >= 80.0:
            return 0.0
        if plagiarism_rate > 20.0:
            return round(raw_score * 0.5, 2)
        return round(raw_score, 2)

    def grade_single_submission(self, student_text: str, rubrics: list, plagiarism_rate: float = 0.0) -> dict:
        """Chấm điểm tự động từng ý theo thang điểm Rubric và sinh giải thích"""
        student_words = set(self.processor.preprocess_text(student_text))
        breakdown = []
        raw_total = 0.0

        for r in rubrics:
            idea_words = set(self.processor.preprocess_text(r["idea_content"]))
            if not idea_words:
                match_ratio = 0.0
            else:
                common = student_words.intersection(idea_words)
                match_ratio = len(common) / len(idea_words)

            # Quy đổi tỷ lệ khớp ý sang điểm thành phần
            earned = round(r["max_score"] * min(match_ratio * 1.2, 1.0), 2)
            raw_total += earned

            if match_ratio >= 0.7:
                note = "Đạt yêu cầu: Trình bày đầy đủ nội dung trọng tâm của ý."
            elif match_ratio >= 0.35:
                note = "Đạt một phần: Có đề cập ý chính nhưng còn thiếu chi tiết/từ khóa."
            else:
                note = "Chưa đạt: Chưa nêu được nội dung của ý này trong bài làm."

            breakdown.append({
                "idea_content": r["idea_content"],
                "max_score": r["max_score"],
                "earned_score": earned,
                "explanation": note
            })

        final_score = self.calculate_final_score(raw_total, plagiarism_rate)
        comment = f"Điểm thô: {round(raw_total, 2)}. "
        if plagiarism_rate >= 80.0:
            comment += f"Bị 0 điểm do tỷ lệ trùng lặp quá cao ({plagiarism_rate}%)."
        elif plagiarism_rate > 20.0:
            comment += f"Bị trừ 50% điểm do phát hiện trùng lặp ({plagiarism_rate}%)."
        else:
            comment += "Bài làm hợp lệ, không vi phạm ngưỡng đạo văn."

        return {
            "total_score": final_score,
            "breakdown": breakdown,
            "comment": comment
        }

    def run_auto_grading(self, assignment_id: int) -> int:
        """Chấm điểm tự động toàn bộ bài nộp của 1 đề bài và lưu vào MySQL"""
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM rubrics WHERE assignment_id = %s", (assignment_id,))
        rubrics = cursor.fetchall()
        if not rubrics:
            cursor.close()
            conn.close()
            raise ValueError("Đề bài này chưa được thiết lập thang điểm (Rubric)!")

        cursor.execute("SELECT id, extracted_text FROM submissions WHERE assignment_id = %s", (assignment_id,))
        submissions = cursor.fetchall()

        count = 0
        for sub in submissions:
            # Lấy tỷ lệ đạo văn cao nhất giữa các sinh viên của bài nộp này (nếu đã quét)
            cursor.execute(
                """SELECT MAX(similarity_rate) AS max_rate FROM plagiarism_results 
                   WHERE assignment_id = %s AND compare_type = 'STUDENT_VS_STUDENT'
                   AND (submission_1_id = %s OR submission_2_id = %s)""",
                (assignment_id, sub["id"], sub["id"])
            )
            plag_row = cursor.fetchone()
            plag_rate = plag_row["max_rate"] if plag_row and plag_row["max_rate"] is not None else 0.0

            res = self.grade_single_submission(sub["extracted_text"], rubrics, plag_rate)
            sql = """
                INSERT INTO grading_results (submission_id, total_score, idea_breakdown, lecturer_comment)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    total_score = VALUES(total_score),
                    idea_breakdown = VALUES(idea_breakdown),
                    lecturer_comment = VALUES(lecturer_comment)
            """
            cursor.execute(sql, (
                sub["id"],
                res["total_score"],
                json.dumps(res["breakdown"], ensure_ascii=False),
                res["comment"]
            ))
            count += 1

        conn.commit()
        cursor.close()
        conn.close()
        return count