# Week 2: Prompt Engineering

Part of my LLM learning journey (Generative AI Internship roadmap). This week I compared five prompting techniques on the same task and built a script that turns unstructured text into structured JSON using the Gemini API.

## What I learned

- **Zero-shot vs. few-shot:** asking directly vs. showing an example first
- **System vs. user prompts:** standing rules vs. the specific request
- **Chain-of-thought:** guiding the model step by step
- **Structured output:** getting JSON that code can parse reliably
- **Failure modes:** hallucination, inconsistent formatting, ignored instructions in long prompts

## Project structure

```
Week 2-Prompt Engineering/
├── Artical.txt                  # input: news article used for every prompt and the script
├── Prompting/                   # the 5 prompt variants
│   ├── Zero Shot Prompting.txt
│   ├── Few Shot Prompting.txt
│   ├── Chain of Thought.txt
│   ├── Role Based Prompting.txt
│   └── JSON Output.txt
├── Outputs/                     # the model's answer to each prompt
│   ├── Zero Shot Prompting Answer.txt
│   ├── Few Shot Prompting Answer.txt
│   ├── Chain of Thought Answer.txt
│   ├── Role Based Answer.txt
│   └── JSON Output Prompting Answer.txt
├── extract_invoice.py           # structured extraction script (text -> JSON)
├── extraction_output.json       # result of running the script
├── NOTES.md                     # write-up: which technique worked best and why
├── requirements.txt             # Python packages
├── .gitignore                   # keeps .env, .venv and .vscode out of Git
└── README.md
```

## Flow of the project

```
Artical.txt ──► Prompting/*.txt ──► Gemini ──► Outputs/*.txt ──► compare ──► NOTES.md
     │
     └────────► extract_invoice.py ──► Gemini (JSON mode) ──► extraction_output.json
```

1. **Pick one article** (`Artical.txt`), a news piece about AI in urban transportation in Surat.
2. **Write 5 prompts** for the same task, one per technique, in `Prompting/`.
3. **Run each prompt** in Gemini and save the answer in `Outputs/`.
4. **Compare the answers** and record my observations in `NOTES.md`.
5. **Run the extraction script**, which reads the article and saves structured JSON to `extraction_output.json`.

## Part 1: Five prompt variants

The same task, understanding and summarizing the article, is done five ways.

| # | Technique | What the prompt asks |
|---|-----------|----------------------|
| 1 | Zero-shot | Summarize the article in 3 sentences, with no example |
| 2 | Few-shot | Summarize in the style of an example I provide |
| 3 | Chain-of-thought | Explain step by step: Title, Problem, Cause, Solution, Summary |
| 4 | Role-based | "Act as a journalist" and explain what it is, its focus, why it matters and its impact |
| 5 | JSON output | Return valid JSON with Title, Problem, Solution, Name, Date and a very short summary |

## Part 2: Structured extraction script

`extract_invoice.py` reads `Artical.txt`, splits it into blocks (separated by blank lines), sends each block to Gemini, and returns one JSON object per block with fields such as `name`, `date`, `city`, `country`, `technologies`, `features`, `category`, `language`, `word_count`, `chalanges` and `sentimate analysis`. Results are printed and saved to `extraction_output.json`.

Example (shortened):

```json
{
  "name": null,
  "date": "2026-12-08",
  "city": "Surat",
  "country": "India",
  "category": "Urban Transportation",
  "language": "English",
  "sentimate analysis": "Cautiously optimistic"
}
```

How it stays reliable:
- The system prompt demands JSON only and says to use `null` for missing fields (no guessing)
- `temperature=0` for consistent output
- `response_mime_type="application/json"` turns on Gemini's JSON mode
- Markdown fences are stripped, required keys are validated, and bad output is retried up to 2 times

## How to run

**1. Create and activate a virtual environment**

```powershell
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
```

**2. Install the packages**

```bash
pip install -r requirements.txt
```

**3. Add your API key**

Get a free key at [Google AI Studio](https://aistudio.google.com/apikey) and create a `.env` file in this folder:

```
GEMINI_API_KEY=your-key-here
```

Never commit this file. It is listed in `.gitignore`.

**4. Run the script**

```bash
python extract_invoice.py
```

## Key observations

Full write-up in [NOTES.md](NOTES.md). In short:

- **Zero-shot:** fine for simple, short summaries, but can be shallow or misleading.
- **Few-shot:** an example guides the style and format, so the output is more reliable and easier to verify.
- **Chain-of-thought:** step-by-step guidance gives the most control over the output and reduces hallucination.
- **Role-based:** the assigned role sets the level and tone of the explanation.
- **JSON output:** gives clean, structured, categorized output that code can use directly.

## Troubleshooting

| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'google'` | Activate the virtual environment, then `pip install google-genai` |
| `ModuleNotFoundError: No module named 'dotenv'` | `pip install python-dotenv` |
| `401 API key not valid` | Check the key in `.env` and save the file |
| `404 model not found` | Model names change. Copy a current model name from Google AI Studio and update `MODEL` |
| `503 UNAVAILABLE` | The model is busy. Wait a minute or try another Flash model |
