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


## Model comparison
Three local models answered the same 30 operating systems questions,
without access to my notes. Run on a Windows 10 laptop with 12 GB RAM.

| Model | Score (/60) | Tokens/sec | Seconds per answer | Memory (GB) |
|---|---|---|---|---|
| llama3.2:3b | 30 | 8.4 | 15.0 | 2.57 |
| qwen3.5:4b | 50 | 5.8 | 22.1 | 3.15 |
| gemma3:4b | 47 | 6.7 | 19.8 | 2.89 |

| Model | Recall (/20) | Why/how (/20) | Compare (/10) | Calculation (/10) |
|---|---|---|---|---|
| llama3.2:3b | 17 | 9 | 4 | 0 |
| qwen3.5:4b | 20 | 18 | 8 | 4 |
| gemma3:4b | 19 | 15 | 9 | 4 |

### Findings
- Llama 3.2 was fastest but weakest on reasoning and calculations.
- Qwen 3.5 scored highest and was slowest. Its lead over Gemma 3 is small.
- No model got more than 4/10 on calculations.

### How answers were scored
AI-graded (by Claude) against my reference answers: 2 correct,
1 partly correct, 0 wrong. One run and one grading pass.

### Reproduce
Pull `qwen3.5:4b` and `gemma3:4b`, set `LIMIT = 30` in `compare.py`,
then run `python compare.py`. It overwrites `comparison.csv`.
To total the saved scores, run `python summarize.py`.