from difflib import SequenceMatcher
from database.db_helper import DbHelper


class CrossTermPlagiarismService:
    def __init__(self):
        self.db = DbHelper()

    def check_against_past_submissions(self, current_assignment_id: int, min_threshold: float = 40.0):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT id, student_code, student_name, extracted_text "
            "FROM submissions WHERE assignment_id = %s",
            (current_assignment_id,)
        )
        current_subs = cursor.fetchall()

        cursor.execute(
            """
            SELECT s.student_code, s.student_name, s.extracted_text,
                   a.title AS past_assignment
            FROM submissions s
            JOIN assignments a ON s.assignment_id = a.id
            WHERE s.assignment_id != %s
            """,
            (current_assignment_id,)
        )
        past_subs = cursor.fetchall()

        cursor.close()
        conn.close()

        matches = []
        for cur in current_subs:
            cur_text = cur.get("extracted_text") or ""
            for past in past_subs:
                past_text = past.get("extracted_text") or ""
                if not cur_text or not past_text:
                    continue
                ratio = round(SequenceMatcher(None, cur_text, past_text).ratio() * 100, 1)
                if ratio >= min_threshold:
                    matches.append({
                        "SV Hiện Tại": f"{cur['student_code']} - {cur['student_name']}",
                        "Trùng Với SV Cũ": f"{past['student_code']} - {past['student_name']}",
                        "Đợt Thi Cũ": past["past_assignment"],
                        "Tỷ Lệ Trùng (%)": ratio
                    })

        return sorted(matches, key=lambda x: x["Tỷ Lệ Trùng (%)"], reverse=True)