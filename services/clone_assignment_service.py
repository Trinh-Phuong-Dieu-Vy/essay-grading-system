from database.db_helper import DbHelper

class CloneAssignmentService:
    def __init__(self):
        self.db = DbHelper()

    def clone_assignment_with_rubrics(
        self, source_assignment_id: int, target_course_id: int, new_title: str
    ):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM assignments WHERE id = %s",
            (source_assignment_id,),
        )
        src = cursor.fetchone()
        if not src:
            cursor.close()
            conn.close()
            raise ValueError("Không tìm thấy đề thi gốc để nhân bản")

        cursor.execute(
            """
            INSERT INTO assignments (course_id, title, question_text, sample_answer)
            VALUES (%s, %s, %s, %s)
            """,
            (
                target_course_id,
                new_title.strip(),
                src.get("question_text"),
                src.get("sample_answer"),
            ),
        )
        new_assign_id = cursor.lastrowid

        # Sao chép toàn bộ tiêu chí chấm (Rubrics) đi kèm nếu có
        cursor.execute(
            "SELECT * FROM rubrics WHERE assignment_id = %s",
            (source_assignment_id,),
        )
        rubrics = cursor.fetchall()
        for r in rubrics:
            cursor.execute(
                """
                INSERT INTO rubrics (assignment_id, criterion_name, max_score, keywords)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    new_assign_id,
                    r.get("criterion_name", ""),
                    r.get("max_score", 0),
                    r.get("keywords", ""),
                ),
            )

        conn.commit()
        cursor.close()
        conn.close()
        return new_assign_id, len(rubrics)