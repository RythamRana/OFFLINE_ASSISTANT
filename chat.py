from pathlib import Path

from ollama import chat

MODEL = "llama3.2:3b"
MAX_CHARS = 6000

notes = "\n\n".join(
    path.read_text(encoding="utf-8", errors="replace")
    for path in Path("notes").glob("*.txt")
)
if len(notes) > MAX_CHARS:
    print("Warning: notes are too long, so only the start is used.")

system = (
    "You are a study assistant. Answer briefly using the notes below. "
    "If the answer is not in them, reply only: 'Not in your notes.' "
    "Do not add guesses.\n\nNOTES:\n" + notes[:MAX_CHARS]
)
history = []

print("Ask a question, or type exit.")
while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    history.append({"role": "user", "content": question})
    stream = chat(
        model=MODEL,
        messages=[{"role": "system", "content": system}] + history[-5:],
        options={"temperature": 0, "num_ctx": 4096},
        stream=True,
    )

    answer = ""
    for chunk in stream:
        print(chunk.message.content, end="", flush=True)
        answer += chunk.message.content
    print()
    history.append({"role": "assistant", "content": answer})