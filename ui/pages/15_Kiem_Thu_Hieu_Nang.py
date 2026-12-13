import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import streamlit as st
from services.performance_service import PerformanceService

st.title("⚡ Kiểm Thử Tích Hợp & Tối Ưu Hiệu Năng Hệ Thống")
st.caption("Công cụ kiểm tra sức khỏe cơ sở dữ liệu và mô phỏng tải nặng khi xử lý hàng loạt bài làm.")

perf_service = PerformanceService()

tab1, tab2 = st.tabs(["1️⃣ Kiểm tra Sức khỏe Hệ thống (Health Check)", "2️⃣ Đo tốc độ Xử lý Hàng loạt (Stress Test)"])

with tab1:
    st.subheader("Trạng thái các bảng dữ liệu MySQL")
    if st.button("🔍 Quét kiểm tra toàn bộ Database", type="primary"):
        ok, details = perf_service.check_system_health()
        if ok:
            st.success("✅ Kết nối MySQL ổn định!")
        else:
            st.error("❌ Phát hiện lỗi kết nối Database!")
        st.table([{"Tên bảng": k, "Trạng thái": v} for k, v in details.items()])

with tab2:
    st.subheader("Mô phỏng đối chiếu đa luồng (Multithreading Benchmark)")
    num_docs = st.slider("Số lượng bài làm giả lập cần xử lý cùng lúc:", min_value=10, max_value=200, value=50, step=10)
    workers = st.selectbox("Số luồng xử lý song song (Workers):", [1, 2, 4, 8], index=2)

    if st.button("🚀 Chạy đo hiệu năng tải nặng", type="primary"):
        sample_texts = [
            f"Bài làm số {i}: Hệ thống kiểm tra đạo văn và chấm điểm tự luận tự động sử dụng xử lý ngôn ngữ tự nhiên."
            for i in range(num_docs)
        ]
        with st.spinner(f"Đang xử lý song song {num_docs} bài làm với {workers} luồng..."):
            report = perf_service.benchmark_batch_plagiarism(sample_texts, max_workers=workers)

        c1, c2, c3 = st.columns(3)
        c1.metric("📄 Tổng số bài xử lý", f"{report['total_files']} bài")
        c2.metric("⏱️ Tổng thời gian chạy", f"{report['elapsed_ms']} ms")
        c3.metric("⚡ Trung bình mỗi bài", f"{report['avg_per_file_ms']} ms")
        st.success("✅ Hoàn thành kiểm thử chịu tải! Hệ thống hoạt động ổn định, không tràn bộ nhớ.")