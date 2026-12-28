import math
import re
from pathlib import Path

from ollama import embed

paragraphs = []
for path in Path("notes").glob("*.txt"):
    text = path.read_text(encoding="utf-8", errors="replace")
    paragraphs += [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

# (question, words that begin the correct paragraph; None = not in notes)
tests = [
    ("What is a deadlock?", "A deadlock occurs"),
    ("When can processes get stuck forever?", "A deadlock occurs"),
    ("What is the ostrich algorithm?", "A deadlock occurs"),
    ("Why might two threads give different results each run?", "A race condition"),
    ("What does the PCB store?", "A process is a program"),
    ("How is the next task picked for the CPU?", "The scheduler chooses"),
    ("How are pages mapped to frames?", "Paging divides"),
    ("When is a page brought into memory only on first use?", "Demand paging is"),
    ("What is a sixer in cricket?", None),
    ("How do I bake a cake?", None),
    ("Who painted the Mona Lisa?", None),
]

STOPWORDS = {"a", "an", "the", "is", "are", "what", "why", "how", "when",
             "of", "in", "to", "and", "or", "can", "do", "does"}

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS

def get_vectors(texts):
    return embed(model="nomic-embed-text", input=texts).embeddings

def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))

vectors = get_vectors(["search_document: " + p for p in paragraphs])
keyword_hits = embedding_hits = total = 0

for question, expected in tests:
    q = get_vectors(["search_query: " + question])[0]
    score, best = max((similarity(q, v), p) for v, p in zip(vectors, paragraphs))
    if expected is None:
        print(f"UNRELATED  score={score:.2f}  {question}")
        continue
    overlap, keyword_best = max((len(words(question) & words(p)), p) for p in paragraphs)
    k = overlap > 0 and expected in keyword_best
    e = expected in best
    keyword_hits += k
    embedding_hits += e
    total += 1
    print(f"keyword={k!s:5} embedding={e!s:5} score={score:.2f}  {question}")

print(f"\nKeyword: {keyword_hits}/{total}   Embedding: {embedding_hits}/{total}")