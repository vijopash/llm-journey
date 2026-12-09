# Week 3: Embeddings & Vector Search

Part of my LLM learning journey (Generative AI Internship roadmap). This week I learned how embeddings turn text into numbers that capture meaning, and built a script that stores documents in Chroma (a local vector database) and finds the most semantically similar ones for a question. Embeddings are generated locally with Ollama, so no API key or billing is needed.

## What I learned

- **Embedding:** a list of numbers that represents the meaning of a text. Texts with similar meaning get similar numbers, even when they share no words ("How do I get my money back?" lands near "refund").
- **Cosine similarity:** compares the direction of two vectors, not their length. Chroma returns **distance**, where `similarity = 1 - distance`, so a smaller distance means a better match.
- **Vector database:** stores vectors together with their text and metadata, saves them on disk, and finds the nearest ones quickly. Embedding once and storing the result avoids recomputing vectors for every search.
- **Chroma:** the concepts of client, collection, ids, documents, metadata, `upsert` and `query`.
- **Options overview:** Chroma (local, free, simplest), Pinecone (hosted), Weaviate (open-source, feature-rich), pgvector (vector search inside Postgres).
- **One rule:** documents and queries must be embedded with the same model, otherwise the vectors cannot be compared.

## Project structure

```
Week 3-Embeddings & Vector Search/
├── chroma_test.py        # embed -> store in Chroma -> search -> label results
├── requirements.txt      # Python packages
├── .gitignore            # keeps .env, .venv, chroma_db/ and caches out of Git
├── README.md
└── chroma_db/            # created automatically on first run (not committed)
```

## Flow of the project

```
3 FAQ sentences ──► Ollama (nomic-embed-text) ──► vectors ──► Chroma (./chroma_db)

Your question ──► same Ollama model ──► vector ──► Chroma finds nearest
                                                        │
                                                        ▼
                                  text + distance ──► similarity and label
```

## What `chroma_test.py` does

1. **Creates the embedding function** that calls Ollama (`nomic-embed-text`) running on this machine.
2. **Opens a persistent Chroma client** saved in `./chroma_db`, and gets or creates a collection named `faq` that uses cosine distance.
3. **Stores 3 documents** with `upsert`, each with a `topic` metadata label. `upsert` means re-running the script does not create duplicates.
4. **Searches** for "How do I get my money back?" and returns the 2 closest documents.
5. **Prints the similarity** (`1 - distance`) for each match.
6. **Labels each distance** with `label_distance()`, which turns a number into a readable verdict.
7. **Tests the labeller** on sample distances to check every range works, then labels the real results.

### The documents

| ID | Topic | Text |
|---|---|---|
| `doc0` | returns | You can return any item within 30 days for a full refund. |
| `doc1` | shipping | Standard shipping takes 5-7 business days. |
| `doc2` | account | To reset your password, click 'Forgot password' on the login page. |

### How distances are labelled

| Distance | Label |
|---|---|
| below 0.05 | Almost identical meaning |
| 0.05 to below 0.4 | Closely related, usually a good match |
| 0.4 to below 0.7 | Loosely related, check the text yourself |
| 0.7 to 1 | Unrelated |
| above 1 up to 2 | Opposite direction (rare for text) |
| below 0 or above 2 | Invalid |

These cutoffs are rough guides, not official rules. Each embedding model spreads its scores differently, so the numbers should be adjusted after testing your own queries.

## How to run

**1. Install Ollama and download the embedding model**

Install Ollama from [ollama.com](https://ollama.com), make sure it is running, then:

```bash
ollama pull nomic-embed-text
ollama list
```

**2. Create and activate a virtual environment**

```powershell
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Run the script**

The folder name contains `&`, so wrap the path in quotes in PowerShell:

```powershell
cd "Week 3-Embeddings & Vector Search"
python chroma_test.py
```

No API key is needed. You should see the number of stored documents, the two closest documents to the question with their similarity, and then the labelled results. The refund sentence should rank first for the example question.

## Key observations

- Chroma's default distance is not cosine, so the collection is created with `metadata={"hnsw:space": "cosine"}`. Only then does `1 - distance` equal cosine similarity.
- The ranking matters more than any single score. Comparing a good query with a deliberately unrelated one shows what a weak match looks like for this model.
- A vector search always returns the closest documents, even when none of them is really relevant, so the score and the returned text both need checking.
- Embeddings capture topic well but details poorly, so two sentences that differ only in a number can look very similar.

## Limitations

- The collection holds only 3 short documents and the script runs one example query, which is enough to show the full pipeline but not to judge search quality.
- The distance cutoffs are untuned guidelines.

## Troubleshooting

| Error | Fix |
|---|---|
| `ImportError: DLL load failed while importing chromadb_rust_bindings` (Windows) | Install the latest [Microsoft Visual C++ Redistributable (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe), restart the terminal and try again |
| `NameError: name 'ef' is not defined` | The embedding function must be created before the collection that uses it |
| Connection refused / `ConnectionError` | Ollama is not running. Start the Ollama app or run `ollama serve` |
| Model not found | Run `ollama pull nomic-embed-text` and check with `ollama list` |
| Dimension mismatch error | The collection was created with a different embedding model. Delete the `chroma_db/` folder and run again |
| `cd` fails on the folder name in PowerShell | Wrap the path in quotes because it contains `&` |
