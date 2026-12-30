from studybuddy.rag import ask_notes

questions = [
    # five your documents answer
    "What is the difference between RANK and DENSE_RANK?",
    "Why can't I filter a window function in WHERE?",
    "What does a fact table store?",
    "When should a schema be snowflaked?",
    "How do I find employees and their managers in one table?",
    # two they should not answer
    "How does CALCULATE work in DAX?",
    "What is the capital of Australia?",
]

for i, q in enumerate(questions, 1):
    answer, sources = ask_notes(q)
    print(f"\n{i}. {q}\n{answer}\n   (retrieved: {', '.join(sources)})")