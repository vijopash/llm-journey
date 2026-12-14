# Week 4: Retrieval-Augmented Generation (RAG), Basic Version

A basic RAG question-answering pipeline that runs fully locally and for free. It loads a PDF, splits it into chunks, embeds them with Ollama, stores them in Chroma, and answers questions with a local LLM using only the retrieved text.

## What I learned

- **Why RAG exists:** an LLM has a knowledge cutoff, has never seen private data, and hallucinates when it doesn't know. RAG gives the model the relevant text at question time (an open-book exam) instead of retraining it.
- **The architecture:** retrieve relevant chunks, inject them into the prompt, generate the answer.
- **Chunking:** the chunk is the unit of retrieval, so chunk size and strategy decide the quality of everything after it.
  - Small chunks: precise matches but little context.
  - Large chunks: more context but blurry, noisy matches.
  - Overlap (10-20%) stops a sentence cut at a boundary from losing its meaning.
- **Strategies studied:** fixed-size (baseline), recursive (best default), sentence-based, structure-aware (headings), semantic, and parent-child.
- **Where RAG breaks:** loading, chunking, retrieval, prompt, generation. Most failures are retrieval failures, not LLM failures.

## How it works

```
INDEXING (once per document)
PDF -> extract text -> chunk -> embed (Ollama) -> store in Chroma (+ page number)

QUERYING (every question)
Question -> embed (same model) -> top-k similar chunks -> prompt (chunks + question) -> local LLM -> answer + pages
```

1. **Load:** `pypdf` extracts text page by page, so each chunk keeps its page number for citations.
2. **Chunk:** `chunkers.py` holds the strategies; the default is recursive (800 characters, 150 overlap).
3. **Embed:** `nomic-embed-text` via Ollama turns each chunk into a vector.
4. **Store:** Chroma collection with cosine distance set explicitly (`hnsw:space`).
5. **Retrieve:** the question is embedded with the same model and the top-k nearest chunks are fetched.
6. **Generate:** `llama3.2` (temperature 0) answers using only the retrieved context, cites page numbers, and says "I can't find this in the document." when the answer is missing.
7. **Guard:** if the best chunk's distance is above `MAX_DISTANCE`, the LLM is skipped and the system refuses.

## Design choices

| Setting | Value | Why |
|---------|-------|-----|
| Embedding model | `nomic-embed-text` | Small, fast, free, local |
| LLM | `llama3.2` | Runs on a normal laptop via Ollama |
| Chunking | Recursive, 800 / 150 | Respects paragraphs and sentences |
| Top-k | 5 | k=4 missed some answers; k=5 gave fuller answers |
| Distance | Cosine | Must be set explicitly in Chroma |
| Temperature | 0 | Stable, factual answers |

## Project structure

```
week4_rag_demo/
├── docs/              # source PDF(s)
├── chunkers.py        # chunking strategies
├── ingest.py          # load -> chunk -> embed -> store
├── ask.py             # retrieve -> prompt -> generate
├── evaluate.py        # retrieval hit-rate test
├── requirements.txt
└── README.md
```

## How to run

Install [Ollama](https://ollama.com) and make sure it is running, then:

```bash
ollama pull nomic-embed-text
ollama pull llama3.2

python -m venv .venv
.venv\Scripts\activate          # Windows (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt

python ingest.py --file docs/your_file.pdf --strategy recursive --size 800
python ask.py                   # ask questions interactively
python evaluate.py              # measure retrieval
```

No API key is needed. Re-run `ingest.py` whenever you change the PDF, chunk settings or embedding model.

## Test log

Source document: *(name of the PDF, number of pages)*

Each question is checked on three things: was the right chunk retrieved, is every claim supported by the chunks (faithful), and was the whole question answered.


## Experiments

**Chunking and k** (hit rate from `evaluate.py`):

## Findings

- **Generic questions fail.** My first `evaluate.py` run scored 0/15 because the questions ("what are the key takeaways?") were vague and the keywords did not exist in the PDF. The pipeline was fine; the tests were bad. Good test questions ask for a specific fact, with a keyword copied from the document.
- **Summary questions are a known limit.** "Main focus" or "conclusion" needs the whole document, but basic RAG only sees a few chunks.
- **Higher k helps, up to a point.** Going from k=4 to k=5 retrieved the missing chunk and gave longer answers. Very high k adds noise and confuses small local models.
- **Longer is not more accurate.** Each answer still has to be checked against the retrieved chunks.
- **Refusal matters most.** The key number is how often the system correctly says "can't find" when the document has no answer.

## Future improvements

- Hybrid search (keyword BM25 plus vectors) for exact terms.
- Reranking: retrieve 20 chunks, keep the best 5.
- Query rewriting for vague questions.
- Metadata filters and parent-child chunking.
- Rebuild this pipeline with LangChain or LlamaIndex (Week 5).
