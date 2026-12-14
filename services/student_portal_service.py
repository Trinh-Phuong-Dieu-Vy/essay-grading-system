from database.db_helper import DbHelper


class StudentPortalService:
    def __init__(self):
        self.db = DbHelper()

    def lookup_results_by_student_code(self, student_code: str):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT s.id AS submission_id,
                   s.student_code,
                   s.student_name,
                   c.course_code,
                   c.course_name,
                   a.title AS assignment_title,
                   g.total_score,
                   g.lecturer_comment
            FROM submissions s
            JOIN assignments a ON s.assignment_id = a.id
            JOIN courses c ON a.course_id = c.id
            LEFT JOIN grading_results g ON s.id = g.submission_id
            WHERE s.student_code = %s
            ORDER BY s.id DESC
        """
        cursor.execute(sql, (student_code.strip(),))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows