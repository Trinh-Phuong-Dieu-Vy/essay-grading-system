from database.db_helper import DbHelper

class AppealManageService:
    def __init__(self):
        self.db = DbHelper()

    def get_all_appeals(self):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT ar.id, ar.submission_id, ar.student_code, ar.reason, ar.status, ar.lecturer_reply,
                   s.student_name, a.title AS assignment_title, g.total_score
            FROM appeal_requests ar
            JOIN submissions s ON ar.submission_id = s.id
            JOIN assignments a ON s.assignment_id = a.id
            LEFT JOIN grading_results g ON s.id = g.submission_id
            ORDER BY ar.created_at DESC
        """
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows