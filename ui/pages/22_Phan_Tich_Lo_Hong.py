import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import streamlit as st
from services.assignment_service import AssignmentService
from services.analytics_service import AnalyticsService

st.title("📊 Phân Tích Lỗ Hổng Kiến Thức & Lỗi Sai Phổ Biến")
assign_svc = AssignmentService()
ana_svc = AnalyticsService()

assignments = assign_svc.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề thi nào.")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected = st.selectbox("Chọn đề thi cần phân tích chất lượng:", list(options.keys()))
df = ana_svc.analyze_class_weaknesses(options[selected])