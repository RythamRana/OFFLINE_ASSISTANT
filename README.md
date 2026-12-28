# Offline Study Assistant

Answers questions from my own notes using local models. No cloud API.

## How it works
Notes are split into paragraphs and embedded with nomic-embed-text.
The two closest paragraphs go to llama3.2:3b, which answers from them.

## Run it
1. Install Ollama, then:
   `ollama pull llama3.2:3b` and `ollama pull nomic-embed-text`
2. `pip install -r requirements.txt`
3. Put `.txt` notes in a `notes/` folder
4. `python rag_chat.py`

## Retrieval results
Top paragraph correct, on 8 questions about my OS notes:

| Method | Correct |
|---|---|
| Keyword overlap | 5/8 |
| Embeddings | 7/8 |

## Limitations
- Small test set, one set of notes
- Both methods missed the question using the abbreviation "PCB"
- A small model can give wrong answers
- No memory between questions in `rag_chat.py`