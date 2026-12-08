# LLM Journey

My learning journey into Large Language Models and Generative AI.

## Week 1: How LLMs Work + Getting Set Up

This week I learned the core ideas behind LLMs (tokens, embeddings, next-token prediction), the difference between base, instruction-tuned and chat models, and made my first API call to an LLM from Python.

### What's in this repo

| File | Purpose |
|---|---|
| `week1_first_api_call.py` | Sends a prompt to the Gemini API and prints the response and token counts |
| `NOTES.md` | My notes in my own words: tokens, embeddings, next-token prediction |
| `requirements.txt` | Python packages needed to run the project |
| `.gitignore` | Keeps secrets and local files (`.env`, `.venv`, `.vscode`) out of Git |

### Tech used

- Python 3.10+
- Google Gemini API (free tier) via the `google-genai` package
- `python-dotenv` for loading the API key from a `.env` file
- VS Code and Git

## How to run it

**1. Clone the repo**

```bash
git clone https://github.com/vijopash/llm-journey.git
cd llm-journey
```

**2. Create and activate a virtual environment**

```powershell
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Add your API key**

Get a free key at [Google AI Studio](https://aistudio.google.com/apikey), then create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your-key-here
```

Never commit this file. It is already listed in `.gitignore`.

**5. Run the script**

```bash
python week1_first_api_call.py
```

You should see a short answer from the model, followed by the number of input and output tokens used.

## Troubleshooting

| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'google'` | Activate the virtual environment, then run `pip install google-genai` |
| `401 API key not valid` | Check the key in `.env` (Gemini keys usually start with `AIza`), then save the file |
| `503 UNAVAILABLE` | The model is busy. Wait a minute or switch to another Flash model |
| `404 model not found` | Model names change. Copy a current free model name from Google AI Studio |

## Key concepts (short version)

- **Token:** a small chunk of text (a word or part of a word) that the model reads as a number.
- **Embedding:** a list of numbers that captures the meaning of a token, so similar words sit close together.
- **Next-token prediction:** the model guesses the next token, adds it to the text, and repeats. This loop is how text is generated.
- **Base vs instruction-tuned vs chat:** a base model continues text, an instruction-tuned model follows instructions, and a chat model is tuned for multi-turn conversation and safety.

See `NOTES.md` for the full explanation in my own words.

## Author

Vineet ([@vijopash](https://github.com/vijopash))
