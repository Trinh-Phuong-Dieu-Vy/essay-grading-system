from database.db_helper import DbHelper
from services.audit_service import AuditService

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
    def resolve_appeal(self, appeal_id: int, submission_id: int, status: str, new_score: float, reply: str):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE appeal_requests SET status = %s, lecturer_reply = %s WHERE id = %s",
            (status, reply, appeal_id)
        )
        if status == "approved":
            cursor.execute("SELECT id FROM grading_results WHERE submission_id = %s", (submission_id,))
            if cursor.fetchone():
                cursor.execute("UPDATE grading_results SET total_score = %s WHERE submission_id = %s", (new_score, submission_id))
            else:
                cursor.execute("INSERT INTO grading_results (submission_id, total_score) VALUES (%s, %s)", (submission_id, new_score))
        conn.commit()
        cursor.close()
        conn.close()
        return True
        audit = AuditService()
        audit.log_action("Giảng viên", f"Xử lý đơn phúc khảo #{appeal_id}", f"Trạng thái: {status}, Điểm mới: {new_score}")