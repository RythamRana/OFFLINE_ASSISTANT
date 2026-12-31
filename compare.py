import csv
import json

from ollama import chat, generate, ps

MODELS = ["llama3.2:3b", "qwen3.5:4b", "gemma3:4b"]
LIMIT = 30 # test run; change to 30 for the real one

with open("questions.json", encoding="utf-8") as file:
    questions = json.load(file)[:LIMIT]

def ask(model, question):
    return chat(
        model=model,
        messages=[
            {"role": "system", "content": "You are an operating systems tutor. Answer in under 100 words."},
            {"role": "user", "content": question},
        ],
        think=False,
        options={"temperature": 0, "num_ctx": 4096, "num_predict": 400},
    )

with open("comparison.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["model", "type", "question", "reference", "answer",
                     "tokens_per_sec", "seconds", "memory_gb", "stopped_by", "score"])

    for model in MODELS:
        ask(model, "Hi")  # warm-up
        memory = next(m.size for m in ps().models if m.model == model) / 1e9

        for number, item in enumerate(questions, 1):
            print(model, number, "/", len(questions))
            r = ask(model, item["question"])
            speed = r.eval_count / (r.eval_duration / 1e9)
            writer.writerow([model, item["type"], item["question"], item["reference"],
                             r.message.content, round(speed, 2),
                             round(r.total_duration / 1e9, 2), round(memory, 2),
                             r.done_reason, ""])
            file.flush()

        generate(model=model, keep_alive=0)  # unload before the next model

print("Saved comparison.csv")