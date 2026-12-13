import sys, os, json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.assignment_service import AssignmentService
from services.plagiarism_service import PlagiarismService
from services.grading_service import GradingService
from services.compare_service import CompareService

<<<<<<< HEAD
#st.set_page_config(page_title="Kiểm Tra Đạo Văn & Chấm Tự Động", page_icon="🤖", layout="wide")
=======
st.set_page_config(page_title="Kiểm Tra Đạo Văn & Chấm Tự Động", page_icon="🤖", layout="wide")

from utils.auth_guard import enforce_auth
enforce_auth()

>>>>>>> 428383f8c554cdb7ef5bf40e04afe554c4c76539
st.title("🤖 Kiểm Tra Đạo Văn & Chấm Điểm Tự Động")

assign_service = AssignmentService()
plag_service = PlagiarismService()
grading_service = GradingService()
compare_service = CompareService()

assignments = assign_service.get_all_assignments()
if not assignments:
    st.warning("⚠️ Chưa có đề bài nào. Vui lòng tạo đề bài và tải bài làm lên trước!")
    st.stop()

options = {f"#{a['id']} - {a['title']}": a["id"] for a in assignments}
selected = st.selectbox("Chọn đề bài cần xử lý:", list(options.keys()))
assignment_id = options[selected]

# Khu vực 2 nút chức năng chính của Nhóm trưởng (SCRUM-19 & SCRUM-20)
col_btn1, col_btn2 = st.columns(2)
with col_btn1:
    if st.button("🔍 1. Chạy Kiểm Tra Đạo Văn Toàn Bộ Bài Nộp", type="primary", use_container_width=True):
        with st.spinner("Đang đối chiếu văn bản và lưu kết quả vào MySQL..."):
            total_pairs = plag_service.run_plagiarism_check(assignment_id)
            st.success(f"✅ Đã quét xong {total_pairs} lượt đối chiếu đạo văn!")

with col_btn2:
    if st.button("📝 2. Chạy Tự Động Chấm Điểm Theo Thang Điểm", type="primary", use_container_width=True):
        try:
            with st.spinner("Đang chấm điểm từng ý và tính điểm tổng kết..."):
                total_graded = grading_service.run_auto_grading(assignment_id)
                st.success(f"✅ Đã chấm điểm tự động thành công cho {total_graded} bài làm!")
        except ValueError as e:
            st.error(f"❌ {str(e)}")

st.divider()
st.subheader("🔎 Chi Tiết Đối Chiếu Đoạn Trùng Lặp")

results = plag_service.get_plagiarism_results(assignment_id)
if not results:
    st.info("Chưa có dữ liệu đối chiếu. Hãy bấm nút **Chạy Kiểm Tra Đạo Văn** ở trên.")
else:
    pair_labels = {}
    for r in results:
        if r["compare_type"] == "STUDENT_VS_SAMPLE":
            label = f"[Với Đáp Án Mẫu] {r['code_1']} - {r['name_1']} ({r['similarity_rate']}%)"
        else:
            label = f"[Sinh Viên VS Sinh Viên] {r['code_1']} ({r['name_1']}) VS {r['code_2']} ({r['name_2']}) — {r['similarity_rate']}%"
        pair_labels[label] = r

    chosen_label = st.selectbox("Chọn cặp đối chiếu cần xem chi tiết:", list(pair_labels.keys()))
    data = pair_labels[chosen_label]
    segments = json.loads(data["matched_segments"]) if data["matched_segments"] else []

    st.metric(
        "Tỷ lệ tương đồng phát hiện",
        f"{data['similarity_rate']}%",
        delta="Cảnh báo trùng lặp cao (>50%)" if data["similarity_rate"] > 50 else "Mức an toàn/trung bình",
        delta_color="inverse"
    )

    c1, c2 = st.columns(2)
    with c1:
        with st.container(border=True):
            st.subheader(f"📄 {data['name_1']} ({data['code_1']})")
            st.markdown(compare_service.highlight_text(data["text_1"], segments), unsafe_allow_html=True)
    with c2:
        with st.container(border=True):
            if data["compare_type"] == "STUDENT_VS_SAMPLE":
                st.subheader("📘 Đáp án mẫu của giảng viên")
                st.info("Hệ thống đối chiếu bài làm của sinh viên với đáp án chuẩn.")
            else:
                st.subheader(f"📄 {data['name_2']} ({data['code_2']})")
                st.markdown(compare_service.highlight_text(data["text_2"], segments), unsafe_allow_html=True)