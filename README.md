# LLM Journey

My learning journey into Large Language Models and Generative AI, following the 12-week Generative AI Internship roadmap at Opash Software, Surat. Each week adds a new skill, with code, outputs and notes.

## Progress

| Week | Topic | Status |
|------|-------|--------|
| 1 | How LLMs Work + Getting Set Up | Done |
| 2 | Prompt Engineering | Done |
| 3 | Embeddings & Vector Search | Upcoming |
| 4 | Basic RAG | Upcoming |

## Tech used

- Python 3.10+, VS Code, Git
- Google Gemini API (free tier) via the `google-genai` package
- `python-dotenv` for loading the API key from a `.env` file

---

## Week 1: How LLMs Work + Getting Set Up

**What I learned**
- What an LLM is: tokens, embeddings and next-token prediction
- Base vs. instruction-tuned vs. chat models
- The major providers: OpenAI (GPT), Anthropic (Claude), Google (Gemini) and open-source models (Llama, Mistral)

**What I built**
- Set up the dev environment: Python, VS Code, Git and a virtual environment
- `api_call.py`: sends a prompt to Gemini and prints the response and token counts
- `NOTES.md`: tokens, embeddings and next-token prediction in my own words

**Key concepts**
- **Token:** a small chunk of text the model reads as a number.
- **Embedding:** a list of numbers that captures meaning, so similar words sit close together.
- **Next-token prediction:** the model guesses the next token, adds it, and repeats. This loop generates text.

---

## Week 2: Prompt Engineering

**What I learned**
- **Zero-shot vs. few-shot:** asking directly vs. showing examples first
- **System vs. user prompts:** standing rules vs. the specific request
- **Chain-of-thought:** asking the model to reason step by step
- **Structured output:** getting JSON that code can parse reliably
- **Failure modes:** hallucination, inconsistent formatting, ignored instructions in long prompts

**What I built**
1. **Five prompt variants** for the same task (summarize a news article): zero-shot, few-shot, chain-of-thought, role-based and JSON output, with the outputs compared.
2. **`extract_invoice.py`**: reads invoice-like text from `Artical.txt` and returns structured JSON (name, date, amount, currency).

How the extraction script stays reliable:
- System prompt demands JSON only, with `null` for missing fields
- `temperature=0` and JSON mode (`response_mime_type="application/json"`)
- Fences stripped, keys validated, bad output retried

My observations on which technique worked best are in `Week 2-Prompt Engineering/NOTES.md`.

---

## Repo structure

```
llm-journey/
├── README.md
├── .gitignore
├── LOG.md
├── Week 1-API Connect and Calling
|   ├── .gitignore
|   ├── api_calling.py
|   ├── markdown.md
|   ├── NOTES.md
|   ├── README.md
|   ├── requirements.txt
└── Week 2-Prompt Engineering/
    ├── Outputs/
    |   ├── Chain of Thought Answer.txt
    |   ├── Few Shot Prompting Answer.txt
    |   ├── JSON Output Prompting Answer.txt
    |   ├── Role Based Answer.txt
    |   ├── Zero Shot Prompting Answer.txt
    ├── Prompting/
    |   ├── Chain of Thought.txt
    |   ├── Few Shot Prompting.txt
    |   ├── JSON Output.txt
    |   ├── Role Based Prompting.txt
    |   ├── Zero Shot Prompting.txt
    ├── .gitignore
    ├── Artical.txt
    ├── extract_invoice.py
    ├── extraction_output.json
    ├── NOTES.md
    ├── README.md
    ├── requirements.txt
```

## How to run

**1. Clone and set up**

```bash
git clone https://github.com/vijopash/llm-journey.git
cd llm-journey
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
```

**2. Add your API key**

Get a free key at [Google AI Studio](https://aistudio.google.com/apikey) and create a `.env` file:

```
GEMINI_API_KEY=your-key-here
```

Never commit this file. It is listed in `.gitignore`.

**3. Run a week**

```bash
python api_call.py                 # Week 1

cd "Week 2-Prompt Engineering"     # Week 2
python extract_invoice.py
```

## Troubleshooting

| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'google'` | Activate the virtual environment, then `pip install google-genai` |
| `401 API key not valid` | Check the key in `.env` and save the file |
| `503 UNAVAILABLE` | The model is busy. Wait a minute or try another Flash model |
| `404 model not found` | Copy a current model name from Google AI Studio |

