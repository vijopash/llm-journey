# LLM Journey

My learning journey into Large Language Models, following the 12-week Generative AI Internship roadmap at Opash Software, Surat. Daily progress is in [LOG.md](LOG.md).

| Week | Topic | Deliverable | Status |
|------|-------|-------------|--------|
| 1 | How LLMs Work + Getting Set Up | First API call script + `NOTES.md` | Done |
| 2 | Prompt Engineering | 5 prompt variants, extraction script, write-up | Done |

**Tech:** Python 3.10+, Google Gemini API (`google-genai`), `python-dotenv`, VS Code, Git

## Week 1: How LLMs Work + Getting Set Up

- **Learned:** tokens, embeddings, next-token prediction; base vs. instruction-tuned vs. chat models; major providers (OpenAI, Anthropic, Google, open-source).
- **Built:** dev environment setup and `week1_first_api_call.py`, which sends a prompt to Gemini and prints the response and token counts.
- **Notes:** `NOTES.md` explains tokens and embeddings in my own words.

## Week 2: Prompt Engineering

- **Learned:** zero-shot vs. few-shot, system vs. user prompts, chain-of-thought, structured JSON output, and failure modes (hallucination, inconsistent format, ignored instructions).
- **Built:**
  - Five prompts for the same article: zero-shot, few-shot, chain-of-thought, role-based and JSON output, with outputs saved for comparison.
  - `extract_invoice.py`: turns unstructured text into structured JSON using JSON mode, `temperature=0`, key validation and retries.
- **Observation:** few-shot and chain-of-thought gave the most reliable, controlled answers; JSON output is best when code needs to use the result. Full write-up in `Week 2-Prompt Engineering/NOTES.md`.

## Structure

```
llm-journey/
├── README.md
├── LOG.md
├── requirements.txt
├── week1_first_api_call.py
├── NOTES.md
└── Week 2-Prompt Engineering/
    ├── Artical.txt
    ├── Prompting/
    ├── Outputs/
    ├── extract_invoice.py
    ├── extraction_output.json
    └── NOTES.md
```

## How to run

```bash
git clone https://github.com/vijopash/llm-journey.git
cd llm-journey
python -m venv .venv
.venv\Scripts\activate          # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Create a `.env` file with your free key from [Google AI Studio](https://aistudio.google.com/apikey). Never commit it.

```
GEMINI_API_KEY=your-key-here
```

```bash
python week1_first_api_call.py
cd "Week 2-Prompt Engineering" && python extract_invoice.py
```

## Author

Vineet ([@vijopash](https://github.com/vijopash))
