from functools import lru_cache

from sentence_transformers import CrossEncoder

from app.search import search as keyword_search
from app.semantic import semantic_search


@lru_cache(maxsize=1)
def model():
    return CrossEncoder("cross-encoder/mmarco-mMiniLMv2-L12-H384-v1")


def rerank_search(query, chunks, top_k=3, shortlist=100):
    candidates = {}
    for hit in semantic_search(query, chunks, shortlist) + keyword_search(query, chunks, shortlist):
        candidates[(hit["page"], hit["text"])] = hit  # drops duplicates

    hits = list(candidates.values())
    scores = model().predict([(query, h["text"]) for h in hits])
    best = scores.argsort()[::-1][:top_k]
    return [{**hits[i], "score": round(float(scores[i]), 2)} for i in best]
