from difflib import SequenceMatcher
import pandas as pd
from services.submission_service import SubmissionService


class HeatmapService:
    def __init__(self):
        self.sub_service = SubmissionService()

    def build_similarity_matrix(self, assignment_id: int):
        subs = self.sub_service.get_submissions(assignment_id)
        if not subs:
            return pd.DataFrame()

        labels = [f"{s['student_code']} ({s['student_name']})" for s in subs]
        texts = [s.get("extracted_text") or "" for s in subs]
        n = len(subs)

        matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    matrix[i][j] = 100.0
                else:
                    ratio = SequenceMatcher(None, texts[i], texts[j]).ratio()
                    matrix[i][j] = round(ratio * 100, 1)

        return pd.DataFrame(matrix, index=labels, columns=labels)