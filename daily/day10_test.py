from studybuddy.kb import build_index

store = build_index()
print("Chunks in store:", len(store.get()["ids"]))


def show(docs):
    for d in docs:
        page = d.metadata.get("page_label", "-")
        text = " ".join(d.page_content.split())[:110]
        print(f"   {d.metadata['source']} p.{page}: {text}")


questions = [
    "What is the difference between RANK and DENSE_RANK?",
    "Why can't I filter a window function in WHERE?",
    "What does a fact table store?",
    "When should a schema be snowflaked?",
    "How do I find employees and their managers in one table?",
]
for q in questions:
    print(f"\nQ: {q}")
    show(store.similarity_search(q, k=2))

q = "What are the types of fact tables?"
for k in (2, 6):
    print(f"\n=== similarity, k={k}: {q}")
    show(store.similarity_search(q, k=k))
print(f"\n=== MMR, k=6: {q}")
show(store.max_marginal_relevance_search(q, k=6, fetch_k=14))