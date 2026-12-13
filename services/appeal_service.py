from database.db_helper import DbHelper

class AppealService:
    def __init__(self):
        self.db = DbHelper()

    def submit_appeal(self, submission_id: int, student_code: str, reason: str):
        if not reason or not reason.strip():
            raise ValueError("Lý do phúc khảo không được để trống")

        conn = self.db.get_connection()
        cursor = conn.cursor()
        sql = """
            INSERT INTO appeal_requests (submission_id, student_code, reason)
            VALUES (%s, %s, %s)
        """
        cursor.execute(sql, (submission_id, student_code.strip(), reason.strip()))
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    def get_appeals_by_student(self, student_code: str):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT
                ar.id,
                a.title AS 'Đề Thi',
                ar.reason AS 'Lý Do Phúc Khảo',
                ar.status AS 'Trạng Thái',
                ar.created_at AS 'Ngày Gửi'
            FROM appeal_requests ar
            JOIN submissions s ON ar.submission_id = s.id
            JOIN assignments a ON s.assignment_id = a.id
            WHERE ar.student_code = %s
            ORDER BY ar.id DESC
        """
        cursor.execute(sql, (student_code.strip(),))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows