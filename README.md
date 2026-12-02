# QAQC AI Agent – Construction

Trợ lý QA/QC công trình dạng web: hỏi đáp theo tài liệu nội bộ, tạo checklist khung, phân tích NCR và tạo báo cáo.

## Lưu ý kiến trúc
- Website có thể deploy miễn phí trên Streamlit Community Cloud.
- AI online mặc định dùng Gemini API free tier (tùy model, khu vực, hạn mức và chính sách hiện hành).
- Có thể chọn Ollama nếu API Ollama có thể truy cập từ máy chạy ứng dụng. `localhost` trên cloud không phải máy tính cá nhân.
- Không lưu dữ liệu nhạy cảm trong repository. Bản Community Cloud không nên được xem là kho lưu trữ hồ sơ lâu dài.
- Kho tài liệu bản MVP là tìm kiếm từ khóa, chưa phải RAG/vector search production.

## Chạy local
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Gemini
Tạo API key tại https://aistudio.google.com/app/apikey. Có thể nhập trực tiếp ở sidebar khi chạy thử.
Khi deploy, vào Streamlit App → Settings → Secrets:
```toml
GEMINI_API_KEY = "your_key"
APP_PASSWORD = "change-this-password"
```
Không commit secrets lên GitHub.

## Deploy Streamlit Community Cloud
1. Push toàn bộ thư mục lên GitHub repository.
2. Đăng nhập https://share.streamlit.io bằng GitHub.
3. Create app → chọn repository, branch `main`, entrypoint `app.py`.
4. Deploy, sau đó thiết lập Secrets.
5. Nếu chứa hồ sơ dự án thật, hãy dùng cơ chế xác thực và lưu trữ riêng trước khi chia sẻ đường dẫn.

## Phạm vi MVP
- Nạp PDF, DOCX, TXT, CSV, XLSX.
- Hỏi đáp có đưa đoạn tài liệu liên quan vào prompt.
- Checklist nghiệm thu dạng khung.
- Phân tích NCR dạng bản nháp.
- Xuất báo cáo Markdown.

## Hạn chế và an toàn
- Chưa OCR bản scan/ảnh; cần bổ sung OCR.
- Chưa có phân quyền theo người dùng/dự án, audit log, database bền vững, vector search hoặc workflow phê duyệt.
- Không tự suy diễn số hiệu/điều khoản tiêu chuẩn và dung sai. Phải nạp tài liệu có bản quyền sử dụng hợp pháp, đúng phiên bản.
- Mọi quyết định nghiệm thu, sửa chữa kết cấu và đóng NCR cần người có thẩm quyền xác nhận.
