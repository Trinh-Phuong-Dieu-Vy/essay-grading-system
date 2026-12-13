import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.export_service import ExportService

<<<<<<< HEAD
#st.set_page_config(page_title="Xuất Bảng Điểm & Báo Cáo", page_icon="📥", layout="wide")
=======
st.set_page_config(page_title="Xuất Bảng Điểm & Báo Cáo", page_icon="📥", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("📥 Xuất Bảng Điểm & Báo Cáo Tỷ Lệ Đạo Văn")

assign_sv = AssignmentService()
export_sv = ExportService()
assignments = assign_sv.get_all_assignments()

if not assignments:
    st.warning("Chưa có đề bài nào.")
    st.stop()

opts = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
assign_id = opts[st.selectbox("Chọn đề bài cần xuất báo cáo:", list(opts.keys()))]
df = export_sv.get_export_dataframe(assign_id)

if df.empty:
    st.info("Chưa có dữ liệu bài làm để xuất.")
    st.stop()

st.dataframe(df, use_container_width=True, hide_index=True)

col1, col2, col3 = st.columns(3)
with col1:
    excel_data = export_sv.to_excel_bytes(df)
    st.download_button(
        label="📊 Tải xuống file Excel (.xlsx)",
        data=excel_data,
        file_name=f"Bao_Cao_Diem_De_{assign_id}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        type="primary",
        use_container_width=True
    )
with col2:
    csv_data = df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="📄 Tải xuống file CSV (.csv)",
        data=csv_data,
        file_name=f"Bao_Cao_Diem_De_{assign_id}.csv",
        mime="text/csv",
        use_container_width=True
    )
with col3:
    pdf_data = export_sv.to_pdf_bytes(df, title=f"Bao Cao De #{assign_id}")
    st.download_button(
        label="📑 Tải xuống file PDF (.pdf)",
        data=pdf_data,
        file_name=f"Bao_Cao_Diem_De_{assign_id}.pdf",
        mime="application/pdf",
        use_container_width=True
    )