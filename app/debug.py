from app.evaluate import QUESTIONS
from app.search import load_chunks
from app.semantic import semantic_search

chunks = load_chunks()

for question, expected in QUESTIONS[3:]:  # the three failing ones
    hits = semantic_search(question, chunks, top_k=len(chunks))
    rank = next((i for i, h in enumerate(hits, 1) if expected in h["text"]), None)
    print(f"\nQUESTION: {question}")
    print(f"right answer is at rank {rank} of {len(chunks)}")
    for h in hits[:3]:
        print(f"  [page {h['page']} | {h['score']}] {h['text'][:160]}")
