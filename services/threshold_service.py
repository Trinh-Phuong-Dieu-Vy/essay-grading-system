from database.db_helper import DbHelper


class ThresholdService:
    def __init__(self):
        self.db = DbHelper()

    def update_threshold(self, assignment_id: int, threshold: float) -> bool:
        if threshold < 0 or threshold > 100:
            raise ValueError("Ngưỡng cảnh báo phải từ 0 đến 100%")

        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE assignments SET plagiarism_threshold = %s WHERE id = %s",
                (float(threshold), assignment_id),
            )
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()

    def get_flagged_submissions(self, assignment_id: int, threshold: float):
        if threshold < 0 or threshold > 100:
            raise ValueError("Ngưỡng cảnh báo phải từ 0 đến 100%")

        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT
                s.student_code,
                s.student_name,
                p.similarity_rate AS similarity_score,
                p.compare_type
            FROM submissions s
            JOIN plagiarism_results p ON s.id = p.submission_1_id
            WHERE s.assignment_id = %s AND p.similarity_rate >= %s
            ORDER BY p.similarity_rate DESC
        """
        try:
            cursor.execute(sql, (assignment_id, float(threshold)))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()