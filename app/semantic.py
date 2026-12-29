from functools import lru_cache

from sentence_transformers import SentenceTransformer

from app.search import search as keyword_search


@lru_cache(maxsize=1)
def model():
    # small model that handles english and hindi
    return SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")


@lru_cache(maxsize=4)
def embed(texts):
    return model().encode(list(texts), normalize_embeddings=True)


def semantic_search(query, chunks, top_k=3):
    vectors = embed(tuple(c["text"] for c in chunks))
    query_vector = model().encode(query, normalize_embeddings=True)
    scores = vectors @ query_vector  # cosine similarity
    best = scores.argsort()[::-1][:top_k]
    return [{**chunks[i], "score": round(float(scores[i]), 2)} for i in best]


def hybrid_search(query, chunks, top_k=3):
    # reciprocal rank fusion: a chunk ranked high in either list moves up
    points, found = {}, {}
    for results in (keyword_search(query, chunks, 20), semantic_search(query, chunks, 20)):
        for rank, hit in enumerate(results):
            key = (hit["page"], hit["text"])
            points[key] = points.get(key, 0) + 1 / (60 + rank)
            found[key] = hit
    best = sorted(points, key=points.get, reverse=True)[:top_k]
    return [found[key] for key in best]
