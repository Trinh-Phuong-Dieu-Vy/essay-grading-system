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