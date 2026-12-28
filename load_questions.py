import json

from pydantic import BaseModel

class Question(BaseModel):
    type: str
    question: str
    reference: str
    

with open("questions.json", encoding="utf-8") as file:
    data = json.load(file)

questions = [Question.model_validate(item) for item in data]
print("Loaded", len(questions), "questions")