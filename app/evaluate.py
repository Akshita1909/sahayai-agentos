from app.search import load_chunks, search
from app.semantic import hybrid_search, semantic_search

# (question, text that a correct result must contain)
QUESTIONS = [
    ("Suraksha Bima age group", "18 to 70"),
    ("Jeevan Jyoti annual premium", "₹ 436"),
    ("PMSBY premium", "PMSBY 18 to 70 ₹ 20"),
    ("how much money does my family get if i die", "2 lakhs in case of death"),
    ("what does it cost to insure myself against accidents", "18 to 70 ₹ 20"),
    ("how old can i be and still get life cover", "18 to 50"),
]


def evaluate(name, search_fn, chunks):
    print(f"\n{name}")
    passed = 0
    for question, expected in QUESTIONS:
        found = any(expected in hit["text"] for hit in search_fn(question, chunks))
        passed += found
        print("PASS" if found else "FAIL", "-", question)
    print(f"score: {passed}/{len(QUESTIONS)}")


if __name__ == "__main__":
    from app.rerank import rerank_search

    chunks = load_chunks()
    evaluate("keyword", search, chunks)
    evaluate("meaning", semantic_search, chunks)
    evaluate("hybrid", hybrid_search, chunks)
    evaluate("reranked", rerank_search, chunks)
