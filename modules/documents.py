from io import BytesIO
from pathlib import Path

def extract_text(filename, raw):
    ext = Path(filename).suffix.lower()
    if ext == ".txt":
        return raw.decode("utf-8", errors="ignore")
    if ext == ".csv":
        return raw.decode("utf-8", errors="ignore")
    if ext == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(BytesIO(raw))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if ext == ".docx":
        from docx import Document
        doc = Document(BytesIO(raw))
        return "\n".join(p.text for p in doc.paragraphs)
    if ext == ".xlsx":
        from openpyxl import load_workbook
        wb = load_workbook(BytesIO(raw), data_only=True, read_only=True)
        lines = []
        for ws in wb.worksheets:
            lines.append(f"SHEET: {ws.title}")
            for row in ws.iter_rows(values_only=True):
                vals = [str(v) for v in row if v is not None]
                if vals: lines.append(" | ".join(vals))
        return "\n".join(lines)
    raise ValueError("Định dạng chưa hỗ trợ")
