import json
import re
import sys
from pathlib import Path

from rank_bm25 import BM25Okapi

PAGES = Path("data/processed/dfs-pages.jsonl")
# matches the start of numbered headings like "6.7.1. Pradhan" or "9.5 Insurance"
SECTION = re.compile(r"(?<![\d.])(?=\d{1,2}\.\d{1,2}(?:\.\d{1,2})?\.? +[A-Z])")


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def heading_of(section):
    if not re.match(r"\d", section):
        return ""
    return " ".join(section.split("—")[0].split()[:10])


def make_chunks(pages, size=50, overlap=15):
    chunks = []
    for page in pages:
        for section in filter(str.strip, SECTION.split(page["text"])):
            heading = heading_of(section)
            words = section.split()
            for start in range(0, len(words), size - overlap):
                body = " ".join(words[start:start + size])
                chunks.append({"doc": page["doc"], "page": page["page"],
                               "text": f"{heading} | {body}" if heading else body})
    return chunks


def search(query, chunks, top_k=3):
    bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])
    scores = bm25.get_scores(tokenize(query))
    ranked = sorted(zip(scores, range(len(chunks))), reverse=True)[:top_k]
    return [{**chunks[i], "score": round(float(score), 2)} for score, i in ranked if score > 0]


def load_chunks():
    with PAGES.open(encoding="utf-8") as f:
        return make_chunks([json.loads(line) for line in f])


if __name__ == "__main__":
    for hit in search(" ".join(sys.argv[1:]), load_chunks()):
        print(f"\n[page {hit['page']} | score {hit['score']}]\n{hit['text']}")
