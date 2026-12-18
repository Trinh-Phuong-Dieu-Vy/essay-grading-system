import pandas as pd
from database.db_helper import DbHelper


class LMSService:
    def __init__(self):
        self.db = DbHelper()

    def parse_lms_student_list(self, csv_file) -> pd.DataFrame:
        df = pd.read_csv(csv_file)
        required = {"student_code", "student_name"}
        if not required.issubset(set(df.columns)):
            raise ValueError("File CSV phải có đủ 2 cột: student_code, student_name")
        return df[["student_code", "student_name"]]