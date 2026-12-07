import pandas as pd
from database.db_helper import DbHelper


class ExportBatchService:
    def __init__(self):
        self.db = DbHelper()

    def get_batch_data(self, course_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT c.course_code AS 'Mã Môn',
                   c.course_name AS 'Tên Môn',
                   a.title AS 'Đề Thi',
                   s.student_code AS 'Mã SV',
                   s.student_name AS 'Họ Tên',
                   g.total_score AS 'Điểm Số',
                   g.lecturer_comment AS 'Nhận Xét'
            FROM courses c
            JOIN assignments a ON c.id = a.course_id
            JOIN submissions s ON a.id = s.assignment_id
            LEFT JOIN grading_results g ON s.id = g.submission_id
            WHERE c.id = %s
        """
        cursor.execute(sql, (course_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        df = pd.DataFrame(rows)
        cols_to_drop = [
            col
            for col in ["id", "submission_id", "checked_at", "created_at"]
            if col in df.columns
        ]
        if cols_to_drop:
            df = df.drop(columns=cols_to_drop)
        return df

    def to_csv_bytes(self, df: pd.DataFrame):
        return df.to_csv(index=False).encode("utf-8-sig")