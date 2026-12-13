import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.dashboard_service import DashboardService

<<<<<<< HEAD
#st.set_page_config(page_title="Dashboard Thống Kê", page_icon="📊", layout="wide")
=======
st.set_page_config(page_title="Dashboard Thống Kê", page_icon="📊", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("📊 Dashboard Thống Kê Phổ Điểm & Đạo Văn")

assign_sv = AssignmentService()
dash_sv = DashboardService()

assignments = assign_sv.get_all_assignments()
if not assignments:
    st.warning("Chưa có đề bài nào.")
    st.stop()

opts = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
assign_id = opts[st.selectbox("Chọn đề bài thống kê:", list(opts.keys()))]

stats = dash_sv.get_assignment_stats(assign_id)
if stats["count"] == 0:
    st.info("Chưa có bài nộp nào cho đề bài này.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Tổng số bài nộp", stats["count"])
c2.metric("Điểm trung bình", f"{stats['avg_score']} đ")
c3.metric("Điểm cao nhất", f"{stats['max_score']} đ")
c4.metric("Cảnh báo đạo văn (>50%)", f"{stats['plag_warnings']} bài")

st.divider()
st.subheader("📈 Biểu đồ phân bố phổ điểm cả lớp")
st.bar_chart(stats["distribution"])