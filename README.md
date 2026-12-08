# GenAI Internship: LLM Journey

My weekly work for the 12-week Generative AI Internship at Opash Software, Surat. Each week has its own folder with code, outputs and notes. Progress is also tracked in `LOG.md`.

## Progress

| Week | Topic | Folder | Status |
|------|-------|--------|--------|
| 1 | How LLMs Work + Getting Set Up | `Week 1-API Connect and Calling/` | Done |
| 2 | Prompt Engineering | `Week 2-Prompt Engineering/` | Done |
| 3 | Embeddings & Vector Search | | Upcoming |
| 4 | Basic RAG | | Upcoming |

---

## Week 1: How LLMs Work + Getting Set Up

**What I learned**
- What an LLM is: tokens, embeddings and next-token prediction
- Base models vs. instruction-tuned models vs. chat models
- The major providers: OpenAI (GPT), Anthropic (Claude), Google (Gemini) and open-source models (Llama, Mistral via Hugging Face)

**What I built**
- Set up the dev environment: Python 3.10+, VS Code, Git and a virtual environment
- `api_call.py`: a script that sends a prompt to an LLM API and prints the response
- `NOTES.md`: my own explanation of tokens and embeddings

**How to run**
```bash
pip install google-genai
$env:GEMINI_API_KEY="your-key"     # Windows PowerShell
python api_call.py
```

---

## Week 2: Prompt Engineering

**What I learned**
- **Zero-shot vs. few-shot:** asking directly vs. showing examples first
- **System vs. user prompts:** standing rules vs. the specific request
- **Chain-of-thought:** asking the model to reason step by step
- **Structured output:** getting JSON that code can parse reliably
- **Failure modes:** hallucination, inconsistent formatting, ignored instructions in long prompts

**What I built**
1. **Five prompt variants** for the same task (summarize a news article): zero-shot, few-shot, chain-of-thought, role-based and JSON output, with outputs saved for comparison.
2. **`extract_invoice.py`**: reads invoice-like text from `invoices.txt` and returns structured JSON (name, date, amount, currency) using Gemini.

How the extraction script stays reliable:
- System prompt demands JSON only, with `null` for missing fields
- `temperature=0` for consistent output
- JSON mode via `response_mime_type="application/json"`
- Fences stripped, keys validated, and bad output retried

**How to run**
```bash
cd "Week 2-Prompt Engineering"
python extract_invoice.py
```

Results are saved to `extraction_output.json`. The write-up on which technique worked best is in `writeup.md`.

---

## Repo structure

```
llm-journey/
├── README.md
├── LOG.md
├── .gitignore
├── Week 1-API Connect and Calling/
│   ├── api_call.py
│   └── markdown.md
│   └── NOTES.md
|   ├── README.md
│   └── .gitignore
|   └── requirements.txt
└── Week 2-Prompt Engineering/
    ├── Outputs/
    |   ├── Chain of Thought Answer.txt
    │   ├── Few Shot Prompting Answer.txt
    |   ├── JSON Output Prompting Answer.txt
    |   ├── Role Based Answer.txt
    |   ├── Zero Shot Prompting Answer.txt
    ├── Prompting/
    |   ├── Chain of Thought.txt
    │   ├── Few Shot Prompting.txt
    |   ├── JSON Output.txt
    |   ├── Role Based Prompting.txt
    |   ├── Zero Shot Prompting.txt
    ├── .gitignore
    ├── article.txt
    ├── extract_invoice.py
    ├── extraction_output.json
    └── NOTES.md
    └── README.md
    └── requirements.txt
```

## Notes

- API keys are read from environment variables and are never committed.
- `.venv/` and `.vscode/` are ignored via `.gitignore`.
