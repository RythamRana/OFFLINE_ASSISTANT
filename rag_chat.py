import re
from pathlib import Path

from ollama import chat

STOPWORDS = {"a", "an", "the", "is", "are", "what", "why", "how", "when",
             "of", "in", "to", "and", "or", "can", "do", "does"}

def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOPWORDS

paragraphs = []
for path in Path("notes").glob("*.txt"):
    text = path.read_text(encoding="utf-8", errors="replace")
    paragraphs += [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
print("Loaded", len(paragraphs), "paragraphs")

def retrieve(question):
    q = words(question)
    scored = [(len(q & words(p)), p) for p in paragraphs]
    scored.sort(reverse=True)
    return [p for score, p in scored[:2] if score > 0]

while True:
    question = input("\nYou (or exit): ").strip()
    if question.lower() == "exit":
        break

    found = retrieve(question)
    if not found:
        print("Not in your notes.")
        continue

    context = "\n\n".join(found)
    response = chat(
        model="llama3.2:3b",
        messages=[
            {"role": "system", "content": "Answer briefly using only these notes. If the answer is not in them, reply only: 'Not in your notes.'\n\nNOTES:\n" + context},
            {"role": "user", "content": question},
        ],
        options={"temperature": 0},
    )
    print(response.message.content)
    print("\n--- Paragraphs used ---\n" + context)