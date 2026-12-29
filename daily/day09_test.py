from itertools import combinations
import numpy as np
from studybuddy.kb import split_docs, get_embeddings
from studybuddy.loaders import load_all

docs = load_all("data")
for size in (300, 1000, 2000):
    chunks = split_docs(docs, size, size // 5)
    cut = sum(not c.page_content.rstrip().endswith((".", "!", "?")) for c in chunks)
    print(f"size {size}: {len(chunks)} chunks, {cut} don't end with . ! or ?")

sentences = [
    "A LEFT JOIN keeps every row from the left table.",            # S1
    "Unmatched rows from the first table still appear, with NULLs.",  # S2
    "A star schema links a fact table to dimension tables.",       # S3
    "I made masala chai this morning.",                            # U1
    "The train to Mumbai was two hours late.",                     # U2
    "Join us at the left side of the table for dinner.",           # U3 (trap)
]
names = ["S1", "S2", "S3", "U1", "U2", "U3"]
vectors = np.array(get_embeddings().embed_documents(sentences))
vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)

scores = [(float(vectors[i] @ vectors[j]), names[i], names[j])
          for i, j in combinations(range(6), 2)]
print()
for score, a, b in sorted(scores, reverse=True):
    print(f"{a} - {b}: {score:.2f}")