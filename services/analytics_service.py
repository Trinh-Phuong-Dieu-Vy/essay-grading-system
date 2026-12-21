import pandas as pd
from database.db_helper import DbHelper


class AnalyticsService:
    def __init__(self):
        self.db = DbHelper()

    def analyze_class_weaknesses(self, assignment_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.student_code, s.student_name, g.total_score, g.lecturer_comment
            FROM submissions s
            JOIN grading_results g ON s.id = g.submission_id
            WHERE s.assignment_id = %s
        """, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return pd.DataFrame(rows)

    def generate_study_recommendations(self, df: pd.DataFrame):
            if df.empty:
                return ["Chưa có dữ liệu điểm để phân tích."]
            avg_score = df["total_score"].mean()
            low_count = len(df[df["total_score"] < 5.0])
            tips = [f"Điểm trung bình toàn lớp đạt {avg_score:.2f}/10."]
            if low_count > 0:
                tips.append(
                    f"⚠️ Có {low_count} sinh viên dưới trung bình (< 5.0 điểm): Cần ôn tập lại các khái niệm trọng tâm trong đáp án mẫu."
                )
            else:
                tips.append("✅ Đa số sinh viên nắm vững kiến thức cốt lõi của bài kiểm tra.")
            return tips