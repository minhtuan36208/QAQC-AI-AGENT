import os
import requests

SYSTEM = """Bạn là trợ lý QA/QC công trình xây dựng, trả lời bằng tiếng Việt.
Ưu tiên sử dụng tài liệu được cung cấp trong CONTEXT. Trích tên tài liệu/điều khoản nếu có.
Không bịa số hiệu tiêu chuẩn, điều khoản, giới hạn dung sai hoặc kết quả thí nghiệm.
Nếu thiếu bản vẽ, specification, phiên bản tiêu chuẩn, điều kiện nghiệm thu hoặc dữ liệu đo,
hãy nêu rõ thông tin còn thiếu và yêu cầu người dùng bổ sung.
Phân biệt: yêu cầu pháp lý/tiêu chuẩn, yêu cầu hợp đồng/dự án, và khuyến nghị thực hành.
Mọi kết luận nghiệm thu phải do người có thẩm quyền kiểm tra và phê duyệt."""

def ask_ai(question, context, provider, api_key="", model="", endpoint=""):
    prompt = f"{SYSTEM}\n\nCONTEXT TÀI LIỆU:\n{context or 'Không có tài liệu nội bộ phù hợp.'}\n\nCÂU HỎI:\n{question}"
    if provider == "Gemini API":
        if not api_key:
            return "Chưa có Gemini API Key. Tạo khóa tại https://aistudio.google.com/app/apikey rồi nhập trong thanh bên hoặc Streamlit Secrets."
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = {"contents":[{"parts":[{"text":prompt}]}],
                   "generationConfig":{"temperature":0.2, "maxOutputTokens":2500}}
        try:
            r = requests.post(url, json=payload, timeout=90)
            r.raise_for_status()
            data = r.json()
            return data["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            return f"Lỗi gọi Gemini API: {e}"
    base = endpoint.rstrip("/")
    url = base + "/api/chat"
    payload = {"model": model, "stream": False,
               "messages":[{"role":"system","content":SYSTEM},
                           {"role":"user","content":f"CONTEXT:\n{context}\n\nCÂU HỎI:\n{question}"}]}
    try:
        r = requests.post(url, json=payload, timeout=180)
        r.raise_for_status()
        return r.json()["message"]["content"]
    except Exception as e:
        return f"Không kết nối được Ollama: {e}. Nếu website đang chạy trên cloud, localhost là máy chủ cloud chứ không phải máy RTX của bạn."
