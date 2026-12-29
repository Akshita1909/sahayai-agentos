import json
from pathlib import Path

from pypdf import PdfReader

PDF = Path("data/raw/dfs-annual-report-2025-26.pdf")
OUT = Path("data/processed/dfs-pages.jsonl")


def extract_pages(pdf_path):
    pages = []
    for number, page in enumerate(PdfReader(pdf_path).pages, start=1):
        text = " ".join((page.extract_text() or "").split())  # tidy up spaces and line breaks
        if text:
            pages.append({"doc": pdf_path.name, "page": number, "text": text})
    return pages


if __name__ == "__main__":
    pages = extract_pages(PDF)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for page in pages:
            f.write(json.dumps(page, ensure_ascii=False) + "\n")

    print("pages with text:", len(pages))
    print("mention Suraksha Bima:", [p["page"] for p in pages if "suraksha bima" in p["text"].lower()])
