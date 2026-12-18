from database.db_helper import DbHelper

class AuditService:
    def __init__(self):
        self.db = DbHelper()

    def log_action(self, user_name: str, action: str, details: str = ""):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO audit_logs (user_name, action, details) VALUES (%s, %s, %s)",
            (user_name, action, details)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return True