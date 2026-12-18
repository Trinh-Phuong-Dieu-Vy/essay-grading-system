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
    
    def get_logs(self, limit: int = 100):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM audit_logs ORDER BY created_at DESC LIMIT %s", (limit,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows