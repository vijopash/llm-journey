# Daily Log

A short record of what I did, what I got stuck on, and what I learned.

---

## Week 1: How LLMs Work + Getting Set Up

**What I did**
- Set up Python, VS Code, Git and a virtual environment.
- Created the GitHub repo and got a free Gemini API key from Google AI Studio.
- Wrote `api_call.py` to send a prompt to Gemini and print the response and token counts.
- Wrote `NOTES.md` explaining tokens, embeddings and next-token prediction in my own words.

**Got stuck on**
- Storing the API key safely. Fixed by using a `.env` file and adding it to `.gitignore`.
- Model name and availability errors (404 / 503) on the free tier.

**What I learned**
- A token is a chunk of text, and an embedding is a list of numbers that captures meaning.
- Text is generated one token at a time by predicting the next token.
- Secrets must never be committed to Git.

---

## Week 2: Prompt Engineering

**What I did**
- Studied zero-shot, few-shot, chain-of-thought, system vs. user prompts, and structured output.
- Wrote 5 prompt variants for summarizing one news article and saved their outputs.
- Built `extract_invoice.py` to turn invoice-like text from `Artical.txt` into JSON (name, date, city, country, technolgies, features, catagory, location, word_count, language, chalanges, sentimate analysis).
- Wrote the write-up comparing which technique worked best.

**Got stuck on**
- Typos in the Gemini config (`system_instruction`, `response_mime_type`) caused validation errors. Library parameter names must match exactly.
- Git problems: `.vscode` was pushed by mistake, and the week folder looked empty on GitHub. Fixed with `git rm --cached`, `.gitignore` and checking `git status`.

**What I learned**
- Few-shot gives the most consistent format, and chain-of-thought helps accuracy.
- JSON output needs parsing, validation and retries to be reliable, even with JSON mode on.
- Telling the model to return `null` for missing fields reduces made-up values.
