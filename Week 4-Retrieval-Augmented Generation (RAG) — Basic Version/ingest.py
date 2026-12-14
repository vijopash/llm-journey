import argparse
from pathlib import Path

import chromadb
import ollama
from pypdf import PdfReader

from chunkers import STRATEGIES

EMBED_MODEL = "nomic-embed-text"

parser = argparse.ArgumentParser()
parser.add_argument("--file", required=True)
parser.add_argument("--strategy", default="recursive", choices=STRATEGIES)
parser.add_argument("--size", type=int, default=800)
parser.add_argument("--overlap", type=int, default=150)
args = parser.parse_args()


def load_pages(path):
    """Return list of (page_number, text)."""
    p = Path(path)
    if p.suffix.lower() == ".pdf":
        reader = PdfReader(p)
        return [(i + 1, page.extract_text() or "") for i, page in enumerate(reader.pages)]
    return [(1, p.read_text(encoding="utf-8"))]       # .txt / .md


def run_chunker(text):
    fn = STRATEGIES[args.strategy]
    if args.strategy in ("fixed", "recursive"):
        return fn(text, size=args.size, overlap=args.overlap)
    if args.strategy == "heading":
        return fn(text, max_size=args.size)
    return fn(text)


# 1. Load + chunk (per page so we keep page numbers)
documents, metadatas, ids = [], [], []
for page_num, text in load_pages(args.file):
    for j, chunk in enumerate(run_chunker(text)):
        documents.append(chunk)
        metadatas.append({"page": page_num, "source": Path(args.file).name})
        ids.append(f"p{page_num}-c{j}")

print(f"{len(documents)} chunks | strategy={args.strategy} size={args.size}")
print(f"avg length: {sum(map(len, documents)) // max(len(documents), 1)} chars")
print("\n--- sample chunk ---\n", documents[len(documents) // 2][:400], "\n--------------------")

# 2. Embed in batches (nomic works best with this prefix for stored text)
embeddings = []
for i in range(0, len(documents), 32):
    batch = ["search_document: " + d for d in documents[i:i + 32]]
    embeddings.extend(ollama.embed(model=EMBED_MODEL, input=batch)["embeddings"])
    print(f"embedded {min(i + 32, len(documents))}/{len(documents)}")

# 3. Store (cosine distance; reset collection so reruns are clean)
client = chromadb.PersistentClient(path="chroma_db")
try:
    client.delete_collection("docs")
except Exception:
    pass
col = client.create_collection("docs", metadata={"hnsw:space": "cosine"})
col.add(ids=ids, documents=documents, embeddings=embeddings, metadatas=metadatas)
print("Done.")