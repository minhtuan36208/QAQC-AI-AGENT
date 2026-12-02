import streamlit as st
from pathlib import Path
from modules.documents import extract_text
from modules.knowledge import KnowledgeBase
from modules.ai_engine import ask_ai
from modules.qaqc import inspect_checklist, analyze_ncr, build_report

st.set_page_config(page_title="QAQC AI Agent", page_icon="🏗️", layout="wide")
st.title("🏗️ QAQC CONSTRUCTION AI AGENT")
st.caption("Trợ lý QA/QC công trình • Hồ sơ • Hiện trường • NCR • Báo cáo")

# Optional shared password. Configure APP_PASSWORD in Streamlit Secrets for a private demo.
expected = st.secrets.get("APP_PASSWORD", "") if hasattr(st, "secrets") else ""
if expected:
    supplied = st.sidebar.text_input("Mật khẩu truy cập", type="password")
    if supplied != expected:
        st.info("Nhập mật khẩu được cấp để sử dụng hệ thống.")
        st.stop()

with st.sidebar:
    st.header("⚙️ Cấu hình AI")
    provider = st.selectbox("AI Engine", ["Gemini API", "Ollama (máy riêng)"])
    if provider == "Gemini API":
        api_key = st.text_input("Gemini API Key", type="password",
                                value=st.secrets.get("GEMINI_API_KEY", "") if hasattr(st, "secrets") else "")
        model = st.text_input("Model", "gemini-2.5-flash")
        endpoint = ""
    else:
        api_key = ""
        model = st.text_input("Tên model Ollama", "qwen2.5:14b")
        endpoint = st.text_input("Ollama URL", "http://localhost:11434")
    st.caption("Không đưa API key vào GitHub. Dùng Secrets khi triển khai online.")
    st.divider()
    st.caption("Bản MVP: kiểm tra hỗ trợ kỹ thuật, không thay thế phê duyệt của QA/QC hoặc tư vấn thiết kế.")

kb = KnowledgeBase(Path("data"))
tab_chat, tab_docs, tab_check, tab_ncr, tab_report, tab_setup = st.tabs([
    "💬 Hỏi đáp QA/QC", "📚 Thư viện tài liệu", "✅ Checklist", "🚩 Phân tích NCR", "📄 Báo cáo", "ℹ️ Hướng dẫn"
])

with tab_docs:
    st.subheader("Thư viện tiêu chuẩn và hồ sơ dự án")
    uploads = st.file_uploader("Tải tài liệu PDF, DOCX, TXT, CSV, XLSX", type=["pdf","docx","txt","csv","xlsx"], accept_multiple_files=True)
    if uploads and st.button("Lưu tài liệu vào kho"):
        count = 0
        for f in uploads:
            try:
                text = extract_text(f.name, f.getvalue())
                kb.add(f.name, text)
                count += 1
            except Exception as e:
                st.error(f"{f.name}: {e}")
        st.success(f"Đã nạp {count} tài liệu.")
    docs = kb.list_docs()
    st.write(f"**Số tài liệu trong kho:** {len(docs)}")
    for d in docs:
        st.write("•", d)

with tab_chat:
    st.subheader("Hỏi đáp dựa trên tài liệu")
    question = st.text_area("Nhập câu hỏi", placeholder="Ví dụ: Trước khi đổ bê tông sàn cần kiểm tra những nội dung nào?")
    if st.button("Phân tích câu hỏi", type="primary", key="ask"):
        if not question.strip():
            st.warning("Vui lòng nhập câu hỏi.")
        else:
            context = kb.retrieve(question, limit=5)
            with st.spinner("AI đang phân tích..."):
                answer = ask_ai(question, context, provider, api_key, model, endpoint)
            st.markdown(answer)
            if not context:
                st.warning("Chưa tìm thấy tài liệu nội bộ phù hợp. Câu trả lời đang dựa trên kiến thức mô hình; cần đối chiếu hồ sơ dự án và tiêu chuẩn hiện hành.")

with tab_check:
    st.subheader("Kiểm tra checklist nghiệm thu")
    activity = st.text_input("Hạng mục", "Nghiệm thu cốt thép dầm sàn")
    details = st.text_area("Thông tin hiện trường / yêu cầu kỹ thuật", placeholder="Mô tả bản vẽ, spec, vị trí, kết quả kiểm tra...")
    if st.button("Tạo checklist kiểm tra"):
        st.markdown(inspect_checklist(activity, details))

with tab_ncr:
    st.subheader("Phân tích lỗi / NCR")
    defect = st.text_area("Mô tả lỗi không phù hợp", placeholder="Ví dụ: Lớp bê tông bảo vệ cốt thép không đạt...")
    location = st.text_input("Vị trí / cấu kiện")
    evidence = st.text_area("Bằng chứng, kết quả đo, ảnh hoặc tài liệu liên quan")
    if st.button("Phân tích NCR"):
        if not defect.strip():
            st.warning("Hãy mô tả lỗi.")
        else:
            st.markdown(analyze_ncr(defect, location, evidence))

with tab_report:
    st.subheader("Tạo báo cáo QA/QC")
    project = st.text_input("Tên dự án")
    period = st.text_input("Thời gian báo cáo", "Ngày ... / Tuần ...")
    achievements = st.text_area("Công việc đã nghiệm thu / hoàn thành")
    issues = st.text_area("Tồn tại, NCR, công việc chưa đạt")
    actions = st.text_area("Biện pháp và kế hoạch tiếp theo")
    if st.button("Tạo báo cáo"):
        report = build_report(project, period, achievements, issues, actions)
        st.markdown(report)
        st.download_button("Tải báo cáo .md", report, file_name="bao_cao_qaqc.md")

with tab_setup:
    st.subheader("Cài đặt và triển khai")
    st.markdown("""
    **Chạy thử trên Windows**
    1. Cài Python 3.11+ và Git.
    2. Cài Ollama tại https://ollama.com nếu muốn chạy AI trên máy riêng.
    3. Mở Terminal trong thư mục dự án:
    ```bash
    python -m venv .venv
    .venv\\Scripts\\activate
    pip install -r requirements.txt
    streamlit run app.py
    ```
    **Đưa lên GitHub và triển khai website**
    1. Tạo repository GitHub mới, ví dụ `QAQC-AI-Agent`.
    2. Upload toàn bộ mã nguồn trong thư mục này.
    3. Vào https://share.streamlit.io, đăng nhập bằng GitHub.
    4. Chọn repository, branch `main`, file `app.py`, rồi Deploy.
    5. Trong App Settings → Secrets, thêm `GEMINI_API_KEY = "API_KEY_CUA_BAN"`.

    Ollama `localhost` trên máy cá nhân không tự truy cập được từ website cloud. Muốn dùng GPU RTX qua website, cần triển khai Ollama trên máy chủ có GPU và cấu hình URL truy cập an toàn (HTTPS/VPN/reverse proxy). Không mở cổng Ollama công khai không có bảo vệ.

    **Tài liệu đầu vào nên nạp:** TCVN/QCVN được phép sử dụng, chỉ dẫn kỹ thuật (specification), bản vẽ được duyệt, ITP, Method Statement, checklist, biểu mẫu nghiệm thu và quy trình dự án.
    """)
