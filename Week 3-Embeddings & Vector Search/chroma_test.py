import chromadb
from chromadb.utils.embedding_functions.ollama_embedding_function import (OllamaEmbeddingFunction)

# 1. Embedding function (this defines `ef`)
ef = OllamaEmbeddingFunction(
    url="http://localhost:11434",
    model_name="nomic-embed-text",
)

# 2. Client and collection
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="faq",
    embedding_function=ef,
    metadata={"hnsw:space": "cosine"},
)

# 3. Add documents (upsert so re-running doesn't create duplicates)
collection.upsert(
    ids=["doc0", "doc1", "doc2"],
    documents=[
        "You can return any item within 30 days for a full refund.",
        "Standard shipping takes 5-7 business days.",
        "To reset your password, click 'Forgot password' on the login page.",
    ],
    metadatas=[{"topic": "returns"}, {"topic": "shipping"}, {"topic": "account"}],
)
print("Documents stored:", collection.count())
print("==========================================================================================================")

# 4. Search
results = collection.query(
    query_texts=["How do I get my money back?"],
    n_results=2,
)

for doc, dist in zip(results["documents"][0], results["distances"][0]):
    print(round(1 - dist, 3), doc)
    print("==========================================================================================================")

    
def label_distance(dist):
    if dist < 0 or dist > 2:
        return "Invalid"
    elif dist < 0.05:
        return "Almost identical meaning"
    elif dist < 0.4:
        return "Closely related, usually a good match"
    elif dist < 0.7:
        return "Loosely related, check the text yourself"
    elif dist <= 1:
        return "Unrelated"
    else:                      # 1 < dist <= 2
        return "Opposite direction (rare for text)"
print(dist)
print("==========================================================================================================")

# Test with values that broke your version
for dist in [0, 0.1, 0.3, 0.45, 0.6, 0.85, 1.0, 1.5, 2.5, -0.5]:
    print(f"{dist:>5}  ->  {label_distance(dist)}")

print("==========================================================================================================")

for doc, dist in zip(results["documents"][0], results["distances"][0]):
    print(f"{label_distance(dist)} | distance {dist:.3f} | similarity {1 - dist:.3f}")
    print(f"   {doc}\n")