import io
import pandas as pd
from fpdf import FPDF
from database.db_helper import DbHelper


class ExportService:
    def __init__(self):
        self.db = DbHelper()

    def get_export_dataframe(self, assignment_id: int) -> pd.DataFrame:
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT s.student_code AS 'Mã Sinh Viên',
                   s.student_name AS 'Họ và Tên',
                   COALESCE(gr.total_score, 0) AS 'Điểm Tổng Kết',
                   COALESCE((
                       SELECT MAX(pr.similarity_rate) FROM plagiarism_results pr
                       WHERE pr.submission_1_id = s.id OR pr.submission_2_id = s.id
                   ), 0) AS 'Tỷ Lệ Đạo Văn (%)',
                   COALESCE(gr.lecturer_comment, 'Chưa có nhận xét') AS 'Nhận Xét'
            FROM submissions s
            LEFT JOIN grading_results gr ON gr.submission_id = s.id
            WHERE s.assignment_id = %s
            ORDER BY s.student_code ASC
        """
        cursor.execute(sql, (assignment_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return pd.DataFrame(rows)

    def to_excel_bytes(self, df: pd.DataFrame) -> bytes:
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Bang_Diem_Tong_Hop")
        return output.getvalue()

    def to_pdf_bytes(self, df: pd.DataFrame, title: str = "Bao Cao Diem Va Dao Van") -> bytes:
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=10)
        pdf.add_page()
        pdf.add_font("ArialVN", "", r"C:\Windows\Fonts\arial.ttf")
        pdf.add_font("ArialVN", "B", r"C:\Windows\Fonts\arialbd.ttf")

        pdf.set_font("ArialVN", "B", 14)
        pdf.cell(0, 10, title, ln=True)
        pdf.ln(2)

        pdf.set_font("ArialVN", "B", 9)
        # Tổng độ rộng trang A4 (trừ lề 10mm mỗi bên) là 190mm
        col_widths = [48, 34, 16, 22, 70]
        headers = ["Ma SV", "Ho Ten", "Diem", "Dao Van (%)", "Nhan Xet"]
        for w, h in zip(col_widths, headers):
            pdf.cell(w, 8, h, border=1)
        pdf.ln()

        pdf.set_font("ArialVN", "", 8)
        for _, row in df.iterrows():
            diem = row.get("Điểm Tổng Kết", "")
            dao_van = row.get("Tỷ Lệ Đạo Văn (%)", "")
            
            # Làm tròn 2 chữ số thập phân nếu là số
            diem_str = f"{float(diem):.2f}" if str(diem) != "" else ""
            dao_van_str = f"{float(dao_van):.2f}" if str(dao_van) != "" else ""

            values = [
                str(row.get("Mã Sinh Viên", ""))[:26],
                str(row.get("Họ và Tên", ""))[:18],
                diem_str,
                dao_van_str,
                str(row.get("Nhận Xét", ""))[:42],
            ]
            for w, val in zip(col_widths, values):
                pdf.cell(w, 8, val, border=1)
            pdf.ln()

        out = pdf.output()
        return bytes(out) if isinstance(out, (bytearray, bytes)) else out.encode("latin-1")