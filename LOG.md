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
- Built `extract_invoice.py` to turn invoice-like text from `Artical.txt` into JSON (name, date, city, country, technolgies, features, catagory, location, word_count,  language, chalanges, sentimate analysis).
- Wrote the write-up comparing which technique worked best.

**Got stuck on**
- Typos in the Gemini config (`system_instruction`, `response_mime_type`) caused validation errors. Library parameter names must match exactly.
- Git problems: `.vscode` was pushed by mistake, and the week folder looked empty on GitHub. Fixed with `git rm --cached`, `.gitignore` and checking `git status`.

**What I learned**
- Few-shot gives the most consistent format, and chain-of-thought helps accuracy.
- JSON output needs parsing, validation and retries to be reliable, even with JSON mode on.
- Telling the model to return `null` for missing fields reduces made-up values.

---

## Week 3: Embeddings & Vector Search

**What I did**
- Studied what embeddings are, how cosine similarity measures closeness, what a vector database is, and the options (Chroma, Pinecone, Weaviate, pgvector).
- Set up Ollama with the `nomic-embed-text` model so embeddings run locally and for free, and installed `chromadb`.
- Wrote `chroma_test.py`: it embeds documents, stores them in a persistent Chroma collection with cosine distance, searches by meaning, and labels each match by its distance with a `label_distance()` function.
- Wrote the Week 3 `README.md`, `requirements.txt` and `.gitignore`, and updated the main README with a Week 3 section.

**Got stuck on**
- The OpenAI embedding call failed with a "Missing credentials" error because no API key was set. Switched to local Ollama embeddings, which need no key.
- Chroma would not load on Windows (`DLL load failed while importing chromadb_rust_bindings`). The likely cause was a missing Visual C++ runtime.
- A `NameError` because the embedding function `ef` was used before it was defined.
- My first `label_distance()` had gaps and overlaps between ranges. Fixed by using an `elif` chain that only checks the upper limit of each range.
- Git: my local folder had no commits, so it was not linked to the history on GitHub. Fixed by running `git fetch` and `git reset origin/main` instead of forcing a push.

**What I learned**
- An embedding is a numeric representation of meaning, so texts with similar meaning get similar vectors even without shared words.
- Chroma returns distance, so `similarity = 1 - distance`, and a smaller distance means a better match.
- Chroma's default distance is not cosine, so it has to be set explicitly with `hnsw:space`.
- Documents and queries must be embedded with the same model.
- A vector search always returns the closest documents, so I need to check both the score and the text.
- `upsert` avoids duplicate documents when a script is re-run, and the generated `chroma_db/` folder should not be committed.

---

## Week 4: Retrieval-Augmented Generation (RAG), Basic Version

**What I did**
- Studied the RAG architecture (retrieve relevant chunks, inject them into the prompt, generate the answer) and why RAG exists: it reduces hallucination and lets the model answer from my own data without retraining.
- Studied chunking: fixed-size, recursive, sentence-based, structure-aware, semantic and parent-child, and how chunk size and overlap change retrieval quality.
- Compared free embedding models (`nomic-embed-text`, `bge-m3`, `mxbai-embed-large`, and Sentence-Transformers options) and kept `nomic-embed-text` with Ollama.
- Built the pipeline with a local Ollama LLM (`llama3.2`): `chunkers.py`, `ingest.py` (PDF to chunks to embeddings to Chroma, with page numbers), `ask.py` (retrieve, build prompt, generate) and `evaluate.py` (retrieval hit rate).
- Wrote the Week 4 `README.md`, `requirements.txt` and `.gitignore`, and updated the main README and this log.

**Got stuck on**
- `evaluate.py` scored 0/15 because my test questions were generic ("what are the key takeaways?") and the keywords were not in the PDF. The pipeline was fine; the tests were wrong. Fixed by writing specific questions with keywords copied from the document, and by adding a warning when a keyword is not in the document at all.
- Some answers were missing with `TOP_K = 4`. Setting `TOP_K = 5` retrieved the missing chunk and gave longer, more complete answers.

**What I learned**
- The chunk is the unit of retrieval, so bad chunks give bad answers whatever the LLM is.
- Most RAG failures are retrieval failures, not LLM failures, so always print the retrieved chunks and check them first.
- The instruction "use ONLY the context, otherwise say you can't find it" is what reduces hallucination, and a distance guard (`MAX_DISTANCE`) can refuse before the LLM is called.
- Basic RAG is bad at summary questions ("main focus", "conclusion") because it only sees a few chunks.
- A higher k helps up to a point, then adds noise and confuses small local models. A longer answer is not automatically a more accurate one.
- Changing the embedding model means re-running `ingest.py`, and chunks and questions must use the same model.
