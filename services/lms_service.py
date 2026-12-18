import pandas as pd
from database.db_helper import DbHelper


class LMSService:
    def __init__(self):
        self.db = DbHelper()

    def parse_lms_student_list(self, csv_file) -> pd.DataFrame:
        df = pd.read_csv(csv_file)
        required = {"student_code", "student_name"}
        if not required.issubset(set(df.columns)):
            raise ValueError("File CSV phải có đủ 2 cột: student_code, student_name")
        return df[["student_code", "student_name"]]
    def export_lms_gradebook(self, assignment_id: int) -> bytes:
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT s.student_code AS 'Student ID', s.student_name AS 'Full Name',
                   COALESCE(g.total_score, 0) AS 'Final Grade',
                   COALESCE(g.lecturer_comment, '') AS 'Feedback'
            FROM submissions s
            LEFT JOIN grading_results g ON s.id = g.submission_id
            WHERE s.assignment_id = %s
        """, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        df = pd.DataFrame(rows)
        return df.to_csv(index=False).encode("utf-8-sig")