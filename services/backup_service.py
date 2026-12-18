import json
from database.db_helper import DbHelper


class BackupService:
    def __init__(self):
        self.db = DbHelper()
        self.tables = [
            "courses",
            "assignments",
            "rubrics",
            "submissions",
            "grading_results",
            "appeal_requests",
        ]

    def export_database_json(self) -> str:
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        backup_data = {}
        for tbl in self.tables:
            try:
                cursor.execute(f"SELECT * FROM {tbl}")
                backup_data[tbl] = cursor.fetchall()
            except Exception:
                backup_data[tbl] = []
        cursor.close()
        conn.close()
        return json.dumps(backup_data, default=str, ensure_ascii=False, indent=2)
    
    def validate_backup_payload(self, raw_json: str):
        data = json.loads(raw_json)
        if not isinstance(data, dict) or "assignments" not in data:
            raise ValueError("File sao lưu không đúng định dạng cấu trúc hệ thống!")
        return {k: len(v) for k, v in data.items() if isinstance(v, list)}
