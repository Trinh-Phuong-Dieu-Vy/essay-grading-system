import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from database.db_helper import DbHelper

class EmailService:
    def __init__(self):
        self.db = DbHelper()

    def get_submissions_with_scores(self, assignment_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT s.id, s.student_code, s.student_name, 
                   s.student_email, s.is_emailed, 
                   g.total_score, g.lecturer_comment AS feedback
            FROM submissions s
            LEFT JOIN grading_results g ON s.id = g.submission_id
            WHERE s.assignment_id = %s
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

    def send_result_email(self, sender_email: str, app_password: str, to_email: str, student_name: str, score: float, feedback: str, mock_mode: bool = False):
        if not to_email:
            return False, "Thiếu địa chỉ email sinh viên"
        if mock_mode:
            return True, f"[Chế độ Test] Đã gửi giả lập tới {to_email}"
        try:
            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = to_email
            msg["Subject"] = f"[Thông báo kết quả] Điểm bài thi tự luận của bạn {student_name}"
            
            body = f"Chào {student_name},\n\nKết quả bài làm sau:\n- Tổng điểm: {score if score is not None else 'Chưa chấm'}\n- Nhận xét chi tiết: {feedback or 'Không có'}\n\nTrân trọng,\nHệ thống Chấm điểm Tự động."
            msg.attach(MIMEText(body, "plain", "utf-8"))
            
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender_email, app_password)
                server.send_message(msg)
            return True, "Gửi thành công"
        except Exception as e:
            return False, str(e)

    def mark_as_emailed(self, submission_id: int, email: str):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE submissions SET student_email = %s, is_emailed = 1 WHERE id = %s", (email, submission_id))
        conn.commit()
        cursor.close()
        conn.close()