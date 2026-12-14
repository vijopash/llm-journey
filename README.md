# LLM Journey

My learning journey into Large Language Models, following the 12-week Generative AI Internship roadmap at Opash Software, Surat. Daily progress is in [LOG.md](LOG.md).

| Week | Topic | Deliverable | Status |
|------|-------|-------------|--------|
| 1 | How LLMs Work + Getting Set Up | First API call script + `NOTES.md` | Done |
| 2 | Prompt Engineering | 5 prompt variants, extraction script, write-up | Done |
| 3 | Embeddings & Vector Search | Embedding + Chroma search script | Done |
| 4 | Retrieval-Augmented Generation (RAG) | Local RAG Q&A pipeline, README with test log | Done |

**Tech:** Python 3.10+, Google Gemini API (`google-genai`), `python-dotenv`, VS Code, Git, Chroma, Ollama, pypdf

## Week 1: How LLMs Work + Getting Set Up

- **Learned:** tokens, embeddings, next-token prediction; base vs. instruction-tuned vs. chat models; major providers (OpenAI, Anthropic, Google, open-source).
- **Built:** dev environment setup and `api_call.py`, which sends a prompt to Gemini and prints the response and token counts.
- **Notes:** `NOTES.md` explains tokens and embeddings in my own words.

## Week 2: Prompt Engineering

- **Learned:** zero-shot vs. few-shot, system vs. user prompts, chain-of-thought, structured JSON output, and failure modes (hallucination, inconsistent format, ignored instructions).
- **Built:**
  - Five prompts for the same article: zero-shot, few-shot, chain-of-thought, role-based and JSON output, with outputs saved for comparison.
  - `extract_invoice.py`: turns unstructured text into structured JSON using JSON mode, `temperature=0`, key validation and retries.
- **Observation:** few-shot and chain-of-thought gave the most reliable, controlled answers; JSON output is best when code needs to use the result. Full write-up in `Week 2-Prompt Engineering/NOTES.md`.

## Week 3: Embeddings & Vector Search

- **Learned:**
  - Embeddings are a numeric representation of meaning, so similar texts get similar vectors even without shared words.
  - Similarity is measured with cosine similarity. Chroma returns distance, so `similarity = 1 - distance` (smaller distance = better match).
  - A vector database stores vectors with their text and metadata and finds the nearest ones fast, which is why it is needed for search over large document sets.
  - Options: Chroma (local, free, used here), Pinecone (hosted), Weaviate (open-source), pgvector (inside Postgres).
- **Built:** `chroma_test.py`, which embeds documents with Ollama (`nomic-embed-text`, local and free), stores them in a persistent Chroma collection with cosine distance,   searches by meaning and labels each match by its distance.
- **Observation:** documents and queries must use the same embedding model, and the collection must be set to cosine distance explicitly. The search always returns the closest documents, so both the score and the text need checking. Full write-up in `Week 3-Embeddings & Vector Search/README.md`.

## Week 4: Retrieval-Augmented Generation (RAG), Basic Version

- **Learned:**
  - RAG architecture: retrieve relevant chunks, inject them into the prompt, generate the answer. It exists to reduce hallucination and let a model answer from my own data without retraining.
  - Chunking matters most: the chunk is the unit of retrieval. Small chunks give precise but context-poor matches, large chunks give context but noisy matches, and overlap (10-20%) keeps boundary sentences intact.
  - Strategies: fixed-size, recursive (best default), sentence-based, structure-aware, semantic and parent-child.
  - Most RAG failures are retrieval failures, so retrieved chunks must always be checked before blaming the LLM.
- **Built:** a fully local RAG pipeline. `ingest.py` loads a PDF, chunks it (`chunkers.py`), embeds the chunks with Ollama (`nomic-embed-text`) and stores them in Chroma with page numbers. `ask.py` embeds the question, retrieves the top 5 chunks, and asks `llama3.2` to answer using only that context and cite pages. `evaluate.py` measures retrieval hit rate, and a test log records which answers were accurate.
- **Observation:** generic questions ("key takeaways") scored 0/15 because they have no single answer chunk, so tests need specific facts. `TOP_K = 5` retrieved answers that k=4 missed. The "use ONLY the context, otherwise say you can't find it" instruction and a distance guard are what keep answers grounded. Full write-up, test log and experiments in `Week 4-Retrieval-Augmented Generation (RAG)/README.md`.

## Structure

```
llm-journey/
├── README.md
├── LOG.md
├── requirements.txt
├── Week 1-API Connect and Calling
|   ├── NOTES.md
|   ├── api_call.py
├── Week 2-Prompt Engineering/
│   ├── Artical.txt
│   ├── Prompting/
│   ├── Outputs/
│   ├── extract_invoice.py
│   ├── extraction_output.json
│   └── NOTES.md
├── Week 3-Embeddings & Vector Search/
│   ├── chroma_test.py
│   ├── requirements.txt
│   ├── .gitignore
│   └── README.md
└── Week 4-Retrieval-Augmented Generation (RAG)/
    ├── docs/
    ├── chunkers.py
    ├── ingest.py
    ├── ask.py
    ├── evaluate.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md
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
python api_call.py
cd "Week 2-Prompt Engineering" && python extract_invoice.py
```

Week 3 runs locally and needs no API key. Install [Ollama](https://ollama.com), then run these from the repo root:

```bash
ollama pull nomic-embed-text
pip install -r "Week 3-Embeddings & Vector Search/requirements.txt"
cd "Week 3-Embeddings & Vector Search" && python chroma_test.py
```

Week 4 also runs locally with no API key. With Ollama running, run these from the repo root:

```bash
ollama pull nomic-embed-text
ollama pull llama3.2
pip install -r "Week 4-Retrieval-Augmented Generation (RAG)/requirements.txt"
cd "Week 4-Retrieval-Augmented Generation (RAG)"
python ingest.py --file docs/your_file.pdf --strategy recursive --size 800
python ask.py
python evaluate.py
```
