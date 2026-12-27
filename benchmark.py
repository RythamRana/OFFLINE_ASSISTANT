import csv

from ollama import chat

MODEL = "llama3.2:3b"
questions = [
    "What is overfitting?",
    "What is data leakage?",
    "Why do we use cross-validation?",
]

chat(model=MODEL, messages=[{"role": "user", "content": "Hi"}])  # warm-up, not recorded

with open("results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["model", "question", "answer", "tokens",
                     "tokens_per_sec", "total_seconds"])

    for question in questions:
        print("Asking:", question)
        response = chat(
            model=MODEL,
            messages=[{"role": "user", "content": question}],
            options={"temperature": 0},
        )
        speed = response.eval_count / (response.eval_duration / 1e9)
        total = response.total_duration / 1e9
        writer.writerow([MODEL, question, response.message.content,
                         response.eval_count, round(speed, 2), round(total, 2)])

print("Saved results.csv")