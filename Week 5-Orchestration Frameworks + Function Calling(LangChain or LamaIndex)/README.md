# Week 5: Orchestration Frameworks + Function Calling

Rebuilds a raw RAG pipeline with **LangChain** and demonstrates **function calling (tool use)**, all running locally on **Ollama**. No API keys needed.

**Stack:** Python, LangChain, Ollama (`llama3.1:8b` chat/tools, `nomic-embed-text` embeddings), ChromaDB, PyPDF.

## Project structure

```
├── README.md
├── .gitignore
├── requirements.txt
├── rag_langchain.py          # RAG pipeline (LangChain + Chroma)
├── function_calling_raw.py   # tool use with the plain Ollama SDK
├── function_calling_lc.py    # tool use with LangChain @tool
├── LangChain.txt             # my study notes
├── data/                     # PDFs / text files to ask questions about
└── chroma_db/                # auto-generated vector DB (git-ignored)
```

## Core concepts

**Orchestration frameworks.** Libraries (LangChain, LlamaIndex) that package loaders, splitters, vector stores, retrievers, prompts and tools into reusable parts. LangChain is general purpose (chains, agents, tools); LlamaIndex focuses on indexing and querying documents.
- *Helps:* swapping models or vector DBs easily, many integrations, multi-step workflows, tracing.
- *Hurts:* overkill for simple apps, harder debugging through abstractions, fast-changing APIs.
- *Rule of thumb:* start raw, adopt a framework when you re-implement what it already does.

**RAG.** The model answers from your documents instead of only its training data:
`Load → Chunk → Embed → Store (Chroma) → Retrieve top-k → Prompt (context + question) → LLM`.
The prompt tells the model to answer only from the context, or say it doesn't know.

**LCEL.** The `|` operator chains components: `{"context": retriever | format_docs, "question": RunnablePassthrough()} | prompt | llm | StrOutputParser()`.

**Function calling.** The model never runs code. It returns a structured request like `calculator(multiply, 23, 47)`, your code runs it, and the result goes back so the model can write the final answer. Each tool needs a **name**, a **description** (how the model decides when to use it) and a **JSON schema** of parameters.

**Agentic RAG (next step).** Wrap the retriever as a tool so the model chooses between searching docs, calculating, or answering directly.

**Tool Gateway / MCP (from my notes).** LangSmith's Tool Gateway serves tools from MCP servers to agents, using connected apps (credentials), toolkits, policies and three authentication layers. Conceptual only, not implemented here.

## Setup

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text
python -m venv .venv
.venv\Scripts\Activate.ps1        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Requirements: Python 3.10+, Ollama running, about 8 GB RAM (use `llama3.2:3b` on low RAM, but tool calling is less reliable). Put your PDFs or `.txt`/`.md` files in `data/`. Run scripts from the project folder.

## Run

```bash
python rag_langchain.py          # interactive Q&A; type quit to exit
python function_calling_raw.py   # runs 4 test questions, prints each tool call
python function_calling_lc.py    # LangChain version
```

## How the scripts work

**`rag_langchain.py`**: loads PDFs/text from `data/`, splits into 800-character chunks (200 overlap), embeds with `nomic-embed-text`, stores in Chroma, retrieves top 5 chunks, and answers with `llama3.1:8b` at temperature 0. The chat loop ignores empty input and exits cleanly on quit or Ctrl+C.

| LangChain piece | Week 4 raw equivalent |
|-----|-----|
| `PyPDFLoader` / `TextLoader` | file reading code |
| `RecursiveCharacterTextSplitter` | chunking function |
| `Chroma.from_documents` | embed-and-store loop |
| `retriever` | similarity search |
| `prompt \| llm \| parser` | prompt building + LLM call |

**`function_calling_raw.py`**: real functions (`calculator` without `eval()`, mock `lookup_order`, mock `get_weather`), an `AVAILABLE` name-to-function map, tool schemas, and a `run()` loop that calls the model, executes requested tools, appends results to history, and repeats until the model answers or `max_steps` is hit.

**`function_calling_lc.py`**: `@tool` builds the schema from type hints and docstrings, `bind_tools` attaches them, and you still execute the calls and return `ToolMessage`s.

## Example outputs

Replace with your own runs.

```
❓ What's the weather in Surat and what is 100 / 4?
🔧 Calling get_weather({'city': 'Surat'})
🔧 Calling calculator({'operation': 'divide', 'a': 100, 'b': 4})
💬 It's sunny and 32°C in Surat, and 100 / 4 = 25.
```

## Raw code vs LangChain

| Aspect | RAG (Week 4) | LangChain |
|----|----|----|
| Lines of code / time to build | Time and Line of Code Was more than Langchain Version | Time and Line of Code is Less comperitivly RAG |
| Readability | Every step visible | Short, but details hidden |
| Swapping model / vector DB | Rewrite code | Change one class |
| Debugging | Simple | Deeper stack traces |
| API stability | Stable | Changes often |
| 3B vs 8B tool-calling reliability | 3B is Works Best for Small Works | 8B is best for Large and Complex Works and Give Better Result |
| Would I use it for a real project? | RAG for Chatbot and also in Compony Policy | Langchain for Connecting Tools with RAG and Give Better Responce by giving Tool Access |

## Troubleshooting and lessons learned

| Problem | Fix |
|----|----|
| `Directory not found: 'data'` | Create `data/` and run from the project folder |
| `Expected Embeddings ... got []` | Loader matched no files; use `PyPDFLoader` for PDFs |
| `NameError` on a LangChain class | Keep all imports together at the top |
| Endless "I'm ready to answer" loop | Strip input and skip empty lines |
| Duplicate retrieved text | Delete `chroma_db/` before re-indexing or changing embedding model |
| `Connection refused` / `does not support tools` | Start Ollama / use a tool-capable model |
| `langchain-community` DeprecationWarning | Harmless for now |

Tip: if answers look wrong, print the retrieved chunks. Wrong chunks mean a retrieval problem; right chunks with a wrong answer mean a prompt or model problem.

## Known limitations

- The `joke` tool is declared in `function_calling_raw.py` but missing from `AVAILABLE`, so calling it returns `Error: 'joke'`. Implement it or remove it.
- `max_tokens` may be ignored by `ChatOllama`; the output limit option is `num_predict`.
- The RAG script re-embeds all documents on every run. Order and weather data are mock.

## Next steps

Add a `search_documents` tool (agentic RAG), try the prebuilt LangChain agent, show source pages with answers, try LlamaIndex, and write `comparison.md`.

## Learning resources

- LangChain docs: https://docs.langchain.com and free courses at https://academy.langchain.com
- LlamaIndex docs: https://docs.llamaindex.ai
- Ollama tool calling: https://docs.ollama.com/capabilities/tool-calling
- Ollama Python SDK: https://github.com/ollama/ollama-python
- OpenAI function calling guide: https://platform.openai.com/docs/guides/function-calling
- DeepLearning.AI short courses: https://www.deeplearning.ai/short-courses/
- Anthropic, "Building Effective Agents": https://www.anthropic.com/engineering/building-effective-agents
