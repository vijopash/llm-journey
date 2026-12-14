import math
import ollama

def embed(text):
    return ollama.embed(model="nomic-embed-text", input=text)["embeddings"][0]

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

query = embed("How do I reset my password?")
for s in [
    "I forgot my login credentials",
    "Steps to change your account password",
    "The cafeteria serves lunch at noon",
]:
    print(f"{cosine(query, embed(s)):.3f}  {s}")