import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
import pandas as pd
import streamlit as st
from services.analytics_service import AnalyticsService
from services.assignment_service import AssignmentService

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

if df.empty:
    st.info("Đề thi này chưa có bài làm nào được chấm điểm.")
else:
    scores = pd.to_numeric(df["total_score"], errors="coerce")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Số bài đã chấm", len(df))
    c2.metric("Điểm TB", f"{scores.mean():.2f}" if scores.notna().any() else "N/A")
    c3.metric("Cao nhất", f"{scores.max():.2f}" if scores.notna().any() else "N/A")
    c4.metric("Thấp nhất", f"{scores.min():.2f}" if scores.notna().any() else "N/A")

    st.subheader("Phổ điểm sinh viên")
    sort_mode = st.radio(
        "Sắp xếp biểu đồ:",
        ["Điểm tăng dần", "Điểm giảm dần", "Mã SV"],
        horizontal=True,
    )

    chart_df = df.copy()
    chart_df["_score"] = scores
    if sort_mode == "Điểm tăng dần":
        chart_df = chart_df.sort_values(by=["_score", "student_code"], ascending=[True, True])
    elif sort_mode == "Điểm giảm dần":
        chart_df = chart_df.sort_values(by=["_score", "student_code"], ascending=[False, True])
    else:
        chart_df = chart_df.sort_values(by="student_code", ascending=True)

    # Dùng nhãn student_code - student_name để tránh trùng nếu lớp có 2 SV cùng tên
    chart_df["label"] = chart_df["student_code"].astype(str) + " - " + chart_df["student_name"].astype(str)
    chart_height = min(650, max(260, len(chart_df) * 26))
    st.bar_chart(chart_df.set_index("label")["_score"], height=chart_height)

    st.subheader("💡 Nhận định & Gợi ý ôn tập tự động")
    tips = ana_svc.generate_study_recommendations(df)
    tip_list = list(tips) if tips is not None else []
    for tip in tip_list:
        st.info(tip)

    report_text = (
        "BÁO CÁO PHÂN TÍCH LỖ HỔNG KIẾN THỨC LỚP HỌC\n"
        + "=" * 45
        + "\n"
        + "\n".join(str(t) for t in tip_list)
    )
    st.download_button(
        label="⬇️ Tải xuống Báo cáo nhận định (.TXT)",
        data=report_text.encode("utf-8"),
        file_name=f"bao_cao_lo_hong_de_{options[selected]}.txt",
        mime="text/plain",
    )
