import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
import pandas as pd
from services.history_service import HistoryService

st.set_page_config(page_title="Tra Cứu & Lịch Sử Chấm", page_icon="🔎", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

st.title("🔎 Tra Cứu Bài Làm & Lịch Sử Đợt Chấm")

history_sv = HistoryService()

col1, col2, col3 = st.columns(3)
with col1:
    keyword = st.text_input("Tìm theo Mã SV hoặc Họ tên:")
with col2:
    min_score = st.slider("Lọc điểm từ mức:", 0.0, 10.0, 0.0, 0.5)
with col3:
    min_plag = st.slider("Lọc tỷ lệ đạo văn từ (%):", 0.0, 100.0, 0.0, 5.0)

results = history_sv.search_submissions(keyword, min_score, min_plag)
st.write(f"Tìm thấy **{len(results)}** kết quả phù hợp:")
if results:
    df = pd.DataFrame(results)
    df.columns = ["Mã Môn", "Tên Môn", "Đề Bài", "Mã SV", "Họ Tên", "Điểm Số", "Đạo Văn Cao Nhất (%)"]
    st.dataframe(df, use_container_width=True, hide_index=True)
