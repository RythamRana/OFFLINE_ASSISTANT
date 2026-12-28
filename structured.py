from ollama import chat
from pydantic import BaseModel, ValidationError

class Answer(BaseModel):
    definition: str
    example: str

response = chat(
    model="llama3.2:3b",
    messages=[
        {"role": "system", "content": "You are a machine learning tutor. Reply in JSON with a short definition and an example."},
        {"role": "user", "content": "What is data leakage?"},
    ],
    format=Answer.model_json_schema(),
    options={"temperature": 0},
)

try:
    result = Answer.model_validate_json(response.message.content)
    print("Definition:", result.definition)
    print("Example:", result.example)
except ValidationError as error:
    print("Invalid reply:", error)