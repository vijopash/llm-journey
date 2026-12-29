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

---

## Week 5: Orchestration Frameworks + Function Calling

**What I did**
- Studied what LangChain and LlamaIndex do, when a framework helps and when it only adds complexity, and how LCEL (`|`) chains components.
- Studied function calling: the model requests a tool call, my code runs it, and the result goes back to the model. Also read about agentic RAG and MCP / Tool Gateway.
- Rebuilt the Week 4 RAG as `rag_langchain.py` with LangChain, Ollama (`llama3.1:8b`, `nomic-embed-text`) and Chroma.
- Wrote `function_calling_raw.py` with 3 tools (calculator, order lookup, weather) and a run loop, then `function_calling_lc.py` using `@tool` and `bind_tools`.
- Wrote the Week 5 `README.md`, `NOTES.md` and `requirements.txt`, and added one root `.gitignore` for all weeks.

**Got stuck on**
- `Directory not found: 'data'` and then `Expected Embeddings ... got []`. The loader matched no files, and a PDF was being read with `TextLoader`. Fixed by using `PyPDFLoader` for PDFs and printing the number of pages and chunks.
- `NameError` for `RecursiveCharacterTextSplitter` because an import line was lost while editing. Fixed by keeping all imports together at the top.
- The chat loop printed "I'm ready to answer" forever because empty input reached the model. Fixed by stripping input, skipping empty lines and handling `EOFError` and Ctrl+C.
- Git: the push was rejected (non-fast-forward) because GitHub had newer commits. Fixed with `git pull --rebase` instead of forcing. I also found that the `gitignore` files in Weeks 3, 4 and 5 had no leading dot, so they did nothing.

**What I learned**
- A framework removes plumbing but hides detail, so print the retrieved chunks and the prompt to see what the model really receives.
- The model only decides which tool to call and with what arguments. My code runs it, and the result must be appended to the message history.
- Tool descriptions act as instructions, so vague ones lead to the wrong tool. Use explicit operations, never `eval()`, in a calculator.
- The tool loop needs a `max_steps` cap and a `try/except`, because small local models can send bad arguments or loop.
- Re-running the indexing script adds duplicate chunks to Chroma, so delete `chroma_db/` before re-indexing or after changing the embedding model.
- LangChain's API changes often, so check the current docs when an import fails.

---

## Week 6: Building an AI Agent

**What I did**
- Studied how an agent differs from a single prompt and response (multi-step reasoning, tool use, memory) and the difference between workflows and agents.
- Built `agent.py` with Groq (`openai/gpt-oss-120b`) using a think, act, observe loop and 3 tools: `search_wikipedia`, `save_summary` and `draft_email`.
- Added memory in `memory.json`, plus `reset` and `exit` commands and a `MAX_STEPS` limit.
- Ran a multi-step task (look up solar energy, summarize, draft an email) and saved the steps in `run_log.txt`.

**Got stuck on**
- `401 Invalid API Key` errors from Groq. Later requests worked again.
- `413 Request too large` once the saved memory grew long. Still to fix, for example by keeping only recent messages.

**What I learned**
- The model chooses the tool, but my code runs it and returns the result.
- Memory is just earlier messages sent again, so it costs tokens and has a limit.
- A step limit and error handling stop the loop from failing badly.

---

## Week 7: Fine-tuning vs. Prompting vs. RAG

**What I did**
- Studied when prompting or RAG is enough and when to fine-tune, and the idea behind LoRA.
- Chose the comparison exercise (Option B): sorting patient messages into reschedule, cancel, confirm and question.
- Tested zero-shot, few-shot and RAG with `week7.py`, then on 20 harder messages with `advanced.py`.
- Wrote `comparison.md` on cost, accuracy and effort.

**Got stuck on**
- Zero-shot and few-shot first showed 5/20 because replies in mixed order were typed into the wrong rows.
- A score of 0/20 because the reply file had labels without message numbers.

**What I learned**
- Fine-tuning is rarely the first step. Try prompting, then RAG.
- LoRA freezes the model and trains small extra weights, so it needs less memory.
- Check the data and file format before blaming the model. All three methods scored 20/20 on both tests, but the sets are small.
