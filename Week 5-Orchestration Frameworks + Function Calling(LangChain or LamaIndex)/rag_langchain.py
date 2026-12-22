from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# 1. Load
docs = []
for path in Path("data").rglob("*"):
    if path.suffix.lower() == ".pdf":
        docs += PyPDFLoader(str(path)).load()
    elif path.suffix.lower() in (".txt", ".md"):
        docs += TextLoader(str(path), encoding="utf-8").load()

print(f"Loaded {len(docs)} pages/docs")
if not docs:
    raise SystemExit("No documents found. Put .pdf/.txt files inside the data/ folder.")

# 2. Chunk
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=200)
chunks = splitter.split_documents(docs)
print(f"Created {len(chunks)} chunks")

# 3. Embed + store
vectorstore = Chroma.from_documents(
    chunks,
    OllamaEmbeddings(model="nomic-embed-text"),
    persist_directory="chroma_db",
)
retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

# 4. Prompt
prompt = ChatPromptTemplate.from_template(
    """Answer using ONLY the context below. If the answer isn't there, say you don't know.

Context:
{context}

Question: {question}"""
)

def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

# 5. Chain
llm = ChatOllama(model="llama3.1:8b", temperature=0, num_ctx=5000, max_tokens=500,)
chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt | llm | StrOutputParser()
)

if __name__ == "__main__":
    while True:
        try:
            q = input("\nAsk (or 'quit'): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if not q:
            continue                      # ignore empty input, ask again
        if q.lower() in ("quit", "exit", "q"):
            break
        print(chain.invoke(q))