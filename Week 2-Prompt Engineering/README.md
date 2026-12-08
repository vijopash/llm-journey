# Week 2: Prompt Engineering

Part of my LLM learning journey. This week covers how to write effective prompts and how to get reliable structured output from an LLM (Gemini).

## What I learned

- **Zero-shot vs. few-shot:** asking directly vs. showing examples first
- **System vs. user prompts:** standing rules vs. the specific request
- **Chain-of-thought:** asking the model to reason step by step
- **Structured output:** getting JSON that code can parse
- **Failure modes:** hallucination, inconsistent formatting, ignored instructions in long prompts

## Project structure

```
Week 2-Prompt Engineering/
├── article.txt              # news article used for all 5 prompts
├── prompts/
│   ├── 1_zero_shot.txt
│   ├── 2_few_shot.txt
│   ├── 3_chain_of_thought.txt
│   ├── 4_role_based.txt
│   └── 5_json_output.txt
├── outputs/                 # model response for each prompt
├── invoices.txt             # sample invoice-like text (separated by blank lines)
├── extract_invoice.py       # unstructured text -> structured JSON
├── extraction_output.json   # result of running the script
├── writeup.md               # which technique worked best and why
└── README.md
```

## Part 1: Five prompt variants

The same task (summarize a news article) is done five ways, then compared.

| # | Technique | Idea |
|---|-----------|------|
| 1 | Zero-shot | Direct instruction, no examples |
| 2 | Few-shot | Examples included to set style and format |
| 3 | Chain-of-thought | List key facts first, then summarize |
| 4 | Role-based | "Act as a senior news editor..." |
| 5 | JSON output | Fixed keys: headline, summary, key_people, sentiment |

Each prompt is in `prompts/` and its response is in `outputs/`.

## Part 2: Structured extraction script

`extract_invoice.py` reads `invoices.txt`, sends each invoice text to Gemini, and returns JSON:

```json
{"name": "Rahul Mehta", "date": "2026-03-03", "amount": 12500, "currency": "INR"}
```

How it stays reliable:
- System prompt demands JSON only, with `null` for missing fields (no guessing)
- `temperature=0` for consistent output
- `response_mime_type="application/json"` forces JSON mode
- Fences are stripped, keys are validated, and bad output is retried up to 2 times

### Setup and run

```bash
pip install google-genai

# Windows PowerShell
$env:GEMINI_API_KEY="your-key"

# macOS / Linux
export GEMINI_API_KEY="your-key"

python extract_invoice.py
```

Results are printed and saved to `extraction_output.json`.

> Never commit your API key. Use an environment variable.

## Write-up

See [writeup.md](writeup.md) for my observations on which technique worked best for which task.
