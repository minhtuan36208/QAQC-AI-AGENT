import json, re
from pathlib import Path

class KnowledgeBase:
    """Kho tài liệu MVP dạng JSON + tìm kiếm từ khóa; chưa phải vector database."""
    def __init__(self, folder):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.path = self.folder / "knowledge.json"
        if not self.path.exists(): self.path.write_text("[]", encoding="utf-8")

    def _load(self):
        try: return json.loads(self.path.read_text(encoding="utf-8"))
        except Exception: return []

    def add(self, name, text):
        docs = self._load()
        docs = [d for d in docs if d["name"] != name]
        docs.append({"name": name, "text": text[:500000]})
        self.path.write_text(json.dumps(docs, ensure_ascii=False, indent=2), encoding="utf-8")

    def list_docs(self):
        return [d["name"] for d in self._load()]

    def retrieve(self, query, limit=5):
        terms = set(re.findall(r"\w+", query.lower()))
        ranked = []
        for doc in self._load():
            chunks = [doc["text"][i:i+1400] for i in range(0, len(doc["text"]), 1100)]
            for chunk in chunks:
                words = set(re.findall(r"\w+", chunk.lower()))
                score = len(terms & words)
                if score: ranked.append((score, doc["name"], chunk))
        ranked.sort(reverse=True)
        return "\n\n".join(f"[TÀI LIỆU: {name}]\n{chunk}" for _, name, chunk in ranked[:limit])
