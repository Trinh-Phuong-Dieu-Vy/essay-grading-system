import json
from database.db_helper import DbHelper

class ReviewService:
    def __init__(self):
        self.db = DbHelper()

    def get_graded_submissions(self, assignment_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT gr.id AS grade_id, gr.total_score, gr.idea_breakdown, gr.lecturer_comment,
                   s.id AS submission_id, s.student_code, s.student_name, s.extracted_text
            FROM grading_results gr
            JOIN submissions s ON gr.submission_id = s.id
            WHERE s.assignment_id = %s
            ORDER BY s.student_code ASC
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

    def update_grade(self, grade_id: int, new_score: float, new_comment: str):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        sql = "UPDATE grading_results SET total_score = %s, lecturer_comment = %s WHERE id = %s"
        cursor.execute(sql, (new_score, new_comment, grade_id))
        conn.commit()
        cursor.close()
        conn.close()