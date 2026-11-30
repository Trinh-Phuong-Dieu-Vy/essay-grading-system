import pandas as pd
from database.db_helper import DbHelper


class DashboardService:
    def __init__(self):
        self.db = DbHelper()

    def get_assignment_stats(self, assignment_id: int) -> dict:
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT s.student_code, s.student_name,
                   COALESCE(gr.total_score, 0) AS total_score,
                   COALESCE((
                       SELECT MAX(pr.similarity_rate) FROM plagiarism_results pr
                       WHERE pr.submission_1_id = s.id OR pr.submission_2_id = s.id
                   ), 0) AS max_plagiarism
            FROM submissions s
            LEFT JOIN grading_results gr ON gr.submission_id = s.id
            WHERE s.assignment_id = %s
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        if not rows:
            return {"count": 0}

        df = pd.DataFrame(rows)
        bins = [-1, 4.99, 6.49, 7.99, 10.0]
        labels = ["Yếu (<5)", "Trung bình (5-6.5)", "Khá (6.5-8)", "Giỏi (8-10)"]
        df["Xếp loại"] = pd.cut(df["total_score"], bins=bins, labels=labels)
        dist = df["Xếp loại"].value_counts().reindex(labels, fill_value=0)

        return {
            "count": len(df),
            "avg_score": round(float(df["total_score"].mean()), 2),
            "max_score": round(float(df["total_score"].max()), 2),
            "plag_warnings": int((df["max_plagiarism"] > 50.0).sum()),
            "distribution": dist,
            "df": df,
        }