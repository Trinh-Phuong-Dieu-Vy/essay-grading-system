from database.db_helper import DbHelper

class ManualGradingService:
    def __init__(self):
        self.db = DbHelper()

    def get_graded_submissions(self, assignment_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT s.id AS submission_id, s.student_code, s.student_name,
                   g.id AS grading_id, g.total_score, g.lecturer_comment
            FROM submissions s
            LEFT JOIN grading_results g ON s.id = g.submission_id
            WHERE s.assignment_id = %s
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

    def update_score_and_comment(self, submission_id: int, new_score: float, new_comment: str):
        if new_score < 0 or new_score > 10:
            raise ValueError("Điểm số phải nằm trong khoảng từ 0 đến 10")
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM grading_results WHERE submission_id = %s", (submission_id,))
        existing = cursor.fetchone()
        
        if existing:
            cursor.execute(
                "UPDATE grading_results SET total_score = %s, lecturer_comment = %s WHERE submission_id = %s",
                (new_score, new_comment, submission_id)
            )
        else:
            cursor.execute(
                "INSERT INTO grading_results (submission_id, total_score, lecturer_comment) VALUES (%s, %s, %s)",
                (submission_id, new_score, new_comment)
            )
        conn.commit()
        cursor.close()
        conn.close()
        return True