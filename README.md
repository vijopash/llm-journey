# LLM Journey

My learning journey into Large Language Models, following the 12-week Generative AI Internship roadmap at Opash Software, Surat. Daily progress is in [LOG.md](LOG.md).

| Week | Topic | Deliverable | Status |
|------|-------|-------------|--------|
| 1 | How LLMs Work + Getting Set Up | First API call script + `NOTES.md` | Done |
| 2 | Prompt Engineering | 5 prompt variants, extraction script, write-up | Done |
| 3 | Embeddings & Vector Search | Embedding + Chroma search script | Done |
| 4 | Retrieval-Augmented Generation (RAG) | Local RAG Q&A pipeline, README with test log | Done |
| 5 | Orchestration Frameworks + Function Calling | RAG rebuilt in LangChain + function-calling demo | Done |
| 6 | Building an AI Agent | Tool-using agent with memory + run log | Done |
| 7 | Fine-tuning vs. Prompting vs. RAG | Written comparison with test results | Done |

**Tech:** Python 3.10+, Google Gemini API (`google-genai`), `python-dotenv`, VS Code, Git, Chroma, Ollama, pypdf, LangChain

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

## Week 5: Orchestration Frameworks + Function Calling

- **Learned:**
  - Orchestration frameworks (LangChain, LlamaIndex) package loaders, splitters, vector stores, retrievers, prompts and tools into reusable parts. They help with swapping components and multi-step workflows, but add abstraction, harder debugging and fast-changing APIs. Start raw, adopt a framework when I am re-implementing what it already does.
  - LangChain chains parts with the `|` operator (LCEL): `retriever | prompt | llm | parser`.
  - Function calling (tool use): the model never runs code. It returns a structured request, my code runs the function, and the result goes back so the model can write the final answer. Each tool needs a name, a description (how the model decides when to use it) and a JSON schema of parameters.
  - Agentic RAG: wrap the retriever as a tool so the model chooses between searching documents, calculating or answering directly. MCP servers and LangSmith's Tool Gateway are the managed way to serve tools to agents (notes only).
- **Built:** `rag_langchain.py` rebuilds the Week 4 RAG in LangChain (PDF/text loader, recursive splitter 800/200, Chroma, top 5 chunks, `llama3.1:8b` via Ollama). `function_calling_raw.py` gives the model 3 tools (calculator, order lookup, weather) and a loop that runs the tools it requests. `function_calling_lc.py` does the same with the `@tool` decorator and `bind_tools`.
- **Observation:** LangChain made the RAG pipeline much shorter and easier to swap, but I had to print the retrieved chunks to see what was really sent to the model. Raw tool calling taught the mechanism, while `@tool` saved the schema writing. Tools must be described clearly, the loop needs a `max_steps` cap, and a small local model can send bad arguments. Full notes in `Week 5-Orchestration Frameworks + Function Calling(LangChain or LamaIndex)/README.md`.

## Week 6: Building an AI Agent

- **Learned:** an agent works in a loop (think, act, observe) until the task is done, choosing tools and remembering earlier steps. A workflow follows a path fixed in code.
- **Built:** `agent.py` using Groq with three tools (Wikipedia search, save summary, draft email, which never sends), memory in `memory.json` and a step limit.
- **Observation:** it completed the search, summary and email task and handled a follow-up from memory. Long memory later caused `413 Request too large` errors.

## Week 7: Fine-tuning vs. Prompting vs. RAG

- **Learned:** prompting changes the instructions, RAG adds relevant information, and fine-tuning changes model weights. LoRA trains only small added weights. Fine-tuning is rarely the first answer because it needs more data, compute and upkeep.
- **Built:** a comparison on labelling patient messages (Option B). LoRA was considered but not run.
- **Observation:** zero-shot, few-shot and RAG each scored 20/20 on the basic and harder tests, so simple prompting was enough here. The test sets are small and made up.

## Structure

```
llm-journey/
├── README.md
├── LOG.md
├── .gitignore
├── Week 1-API Connect and Calling
|   ├── .gitignore
|   ├── api_call.py
|   ├── NOTES.md
|   ├── README.md
|   └── requirements.txt
├── Week 2-Prompt Engineering/
│   ├── Outputs/
|   |   │   ├── Chain of Thought Answer.txt
|   |   │   ├── Few Shot Prompting Answer.txt
|   |   │   ├── JSON Output Prompting Answer.txt
|   |   │   ├── Role Based Answer.txt
│   |   |   └── Zero Shot Prompting Answer.txt
│   ├── Prompting/
|   |   │   ├── Chain of Thought.txt
|   |   │   ├── Few Shot Prompting.txt
|   |   │   ├── JSON Output.txt
|   |   │   ├── Role Based Prompting.txt
│   |   |   └── Zero Shot Prompting.txt
│   ├── Artical.txt
│   ├── extract_invoice.py
│   ├── extraction_output.json
|   ├── NOTES.md
|   ├── README.MD
│   └── requirements.txt
├── Week 3-Embeddings & Vector Search/
│   ├── chroma_test.py
│   ├── .gitignore
│   ├── README.md
│   └── requirements.txt
├── Week 4-Retrieval-Augmented Generation (RAG)/
|   ├── docs/
|   |   |   └── manual.pdf
|   ├── ask.py
|   ├── chunkers.py
|   ├── embedding_demo.py
|   ├── evaluate.py
|   ├── .gitignore
|   ├── ingest.py
|   ├── RAG Understanding In My Words.txt
|   ├── README.md
|   └── requirements.txt
├── Week 5-Orchestration Frameworks + Function Calling(LangChain or LamaIndex)/
│   ├── data/
│   |   |   └── Practice Document.pdf
│   ├── function_calling_lc.py
│   ├── function_calling_raw.py
│   ├── .gitignore
│   ├── LangChain.txt
│   ├── NOTES.md
│   ├── rag_langchain.py
│   ├── README.md
│   └── requirements.txt
├── Week 6-Building an AI Agent/
│   ├── agent.py
│   ├── agents.txt
│   ├── email_draft.txt
│   ├── README.md
│   ├── requirements.txt
│   ├── run_log.txt
│   └── summary.txt
└── Week 7-Fine-tuning vs. Prompting vs. RAG/
    ├── advanced.py
    ├── comparison.md
    ├── data.csv
    ├── hard.csv
    ├── prompts.md
    ├── README.md
    ├── reply_*.txt
    ├── results.csv
    └── week7.py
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

Week 5 also runs locally with no API key. With Ollama running, run these from the repo root:

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text
pip install -r "Week 5-Orchestration Frameworks + Function Calling(LangChain or LamaIndex)/requirements.txt"
cd "Week 5-Orchestration Frameworks + Function Calling(LangChain or LamaIndex)"
python rag_langchain.py            # put PDFs/text in data/ first
python function_calling_raw.py
python function_calling_lc.py
```

Week 6 needs a free Groq key. Add `GROQ_API_KEY=your-key-here` to `.env` in the Week 6 folder, then:

```bash
cd "Week 6-Building an AI Agent"
pip install groq requests python-dotenv
python agent.py
```

Week 7 needs only Python. Prompts are pasted into an AI chat by hand:

```bash
cd "Week 7-Fine-tuning vs. Prompting vs. RAG"
python week7.py score
python advanced.py score reply_zero.txt
```
