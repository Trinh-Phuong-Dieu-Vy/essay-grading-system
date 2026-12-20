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
        if not raw_json or not raw_json.strip():
            raise ValueError("File sao lưu bị rỗng!")
        try:
            data = json.loads(raw_json)
        except json.JSONDecodeError:
            raise ValueError("File không đúng chuẩn định dạng JSON!")
        if not isinstance(data, dict) or "assignments" not in data:
            raise ValueError("Thiếu cấu trúc bảng dữ liệu hệ thống trong file sao lưu!")
        return {k: len(v) for k, v in data.items() if isinstance(v, list)}

