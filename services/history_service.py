from database.db_helper import DbHelper

class HistoryService:
    def __init__(self):
        self.db = DbHelper()

    def search_submissions(self, keyword: str = "", min_score: float = 0.0, min_plagiarism: float = 0.0):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT c.course_code, c.course_name, a.title AS assignment_title,
                   s.student_code, s.student_name,
                   COALESCE(gr.total_score, 0) AS total_score,
                   COALESCE((
                       SELECT MAX(pr.similarity_rate) FROM plagiarism_results pr
                       WHERE pr.submission_1_id = s.id OR pr.submission_2_id = s.id
                   ), 0) AS max_plagiarism
            FROM submissions s
            JOIN assignments a ON s.assignment_id = a.id
            JOIN courses c ON a.course_id = c.id
            LEFT JOIN grading_results gr ON gr.submission_id = s.id
            WHERE (s.student_code LIKE %s OR s.student_name LIKE %s)
              AND COALESCE(gr.total_score, 0) >= %s
            HAVING max_plagiarism >= %s
            ORDER BY a.id DESC, s.student_code ASC
        """
        kw = f"%{keyword.strip()}%"
        cursor.execute(sql, (kw, kw, min_score, min_plagiarism))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
