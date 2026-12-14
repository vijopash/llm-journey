import chromadb
import ollama

EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2"
TOP_K = 5
MAX_DISTANCE = 0.65      # cosine distance; above this = "probably irrelevant". TUNE THIS.

col = chromadb.PersistentClient(path="chroma_db").get_collection("docs")

PROMPT = """You are a careful assistant answering questions about a document.

Rules:
- Use ONLY the context below. Do not use outside knowledge.
- If the context does not contain the answer, reply exactly: "I can't find this in the document."
- Keep the answer short and mention the page number(s) you used.
- Answer in short bullet points, one per fact, with the page number after each.

CONTEXT:
{context}

QUESTION: {question}

ANSWER:"""


def retrieve(question, k=TOP_K):
    # nomic expects this prefix on queries (different from the one used on documents)
    q_emb = ollama.embed(model=EMBED_MODEL, input="search_query: " + question)["embeddings"][0]
    res = col.query(query_embeddings=[q_emb], n_results=k)
    return list(zip(res["documents"][0], res["metadatas"][0], res["distances"][0]))


def ask(question, k=TOP_K):
    hits = retrieve(question, k)

    # Guard: if even the best chunk is far away, don't bother the LLM
    if not hits or hits[0][2] > MAX_DISTANCE:
        return "I can't find this in the document.", hits

    context = "\n\n---\n\n".join(
        f"[page {m['page']}]\n{doc}" for doc, m, _ in hits
    )
    resp = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(context=context, question=question)}],
        options={"temperature": 0},
    )
    return resp["message"]["content"], hits


if __name__ == "__main__":
    while True:
        q = input("\nQuestion (or 'quit'): ").strip()
        if q.lower() == "quit":
            break
        answer, hits = ask(q)
        print("\nANSWER:", answer)
        if answer == "I can't find this in the document.":
            print("No relevant context found.")
        else:
            print("\n--- retrieved (distance | page | preview) ---")
            for doc, m, dist in hits:
                print(f"{dist:.3f} | p{m['page']} | {doc[:120].replace(chr(10), ' ')}...")