import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.heatmap_service import HeatmapService


from utils.auth_guard import enforce_auth
enforce_auth()

st.title("🔥 Ma Trận Nhiệt (Heatmap) Mức Độ Trùng Lặp Giữa Các Bài Làm")

assign_service = AssignmentService()
heatmap_service = HeatmapService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected = st.selectbox("Chọn đề thi để phân tích chéo:", list(options.keys()))

df_matrix = heatmap_service.build_similarity_matrix(options[selected])
if df_matrix.empty:
    st.info("Chưa có dữ liệu bài làm để vẽ ma trận nhiệt.")
else:
    st.caption("Màu càng đỏ đậm thể hiện tỷ lệ tương đồng (%) giữa hai sinh viên càng cao.")
    try:
        st.dataframe(
            df_matrix.style.background_gradient(cmap="Reds", vmin=0, vmax=100),
            use_container_width=True,
        )
    except ImportError:
        st.warning("💡 Máy chưa cài thư viện matplotlib để tô màu gradient, đang hiển thị bảng ma trận tiêu chuẩn:")
        st.dataframe(df_matrix, use_container_width=True)