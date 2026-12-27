from ollama import chat

response = chat(
    model="llama3.2:3b",
    messages=[{"role": "user", "content": "What is overfitting?"}],
    options={"temperature": 0},
)

print(response.message.content)

seconds = response.eval_duration / 1e9
print("Tokens:", response.eval_count)
print("Tokens/sec:", response.eval_count / seconds)