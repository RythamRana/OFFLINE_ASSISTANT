import math
import re
from pathlib import Path

from ollama import chat, embed

paragraphs = []
for path in Path("notes").glob("*.txt"):
    text = path.read_text(encoding="utf-8", errors="replace")
    paragraphs += [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

def get_vectors(texts):
    return embed(model="nomic-embed-text", input=texts).embeddings

def similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.hypot(*a) * math.hypot(*b))

vectors = get_vectors(["search_document: " + p for p in paragraphs])
print("Indexed", len(paragraphs), "paragraphs")

while True:
    question = input("\nYou (or exit): ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    q = get_vectors(["search_query: " + question])[0]
    scored = sorted(((similarity(q, v), p) for v, p in zip(vectors, paragraphs)), reverse=True)
    context = "\n\n".join(p for score, p in scored[:2])

    response = chat(
        model="llama3.2:3b",
        messages=[
            {"role": "system", "content": "Answer briefly using only these notes. If the answer is not in them, reply only: 'Not in your notes.'\n\nNOTES:\n" + context},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0},
    )
    print(response.message.content)
    print("\nTop scores:", [round(score, 2) for score, p in scored[:2]])
    print("--- Paragraphs used ---\n" + context)