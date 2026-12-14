import math
import re
import ollama

# ---------- 1. Fixed-size with overlap ----------
def fixed_chunks(text, size=800, overlap=150):
    step = size - overlap
    chunks = [text[i:i + size] for i in range(0, len(text), step)]
    return [c.strip() for c in chunks if c.strip()]


# ---------- 2. Recursive (split on paragraphs → lines → sentences → words) ----------
def _split(text, size, seps):
    """Break text into pieces <= size, preferring the biggest natural separator."""
    if len(text) <= size:
        return [text]
    sep, *rest = seps
    if sep == "":                       # last resort: hard cut
        return [text[i:i + size] for i in range(0, len(text), size)]
    pieces = []
    for part in text.split(sep):
        if len(part) <= size:
            pieces.append(part)
        else:
            pieces.extend(_split(part, size, rest))
    return pieces

def recursive_chunks(text, size=800, overlap=150):
    pieces = _split(text, size, ["\n\n", "\n", ". ", " ", ""])
    chunks, current = [], ""
    for p in pieces:
        if current and len(current) + len(p) + 1 > size:
            chunks.append(current.strip())
            current = current[-overlap:] + "\n" + p      # carry overlap forward
        else:
            current = f"{current}\n{p}" if current else p
    if current.strip():
        chunks.append(current.strip())
    return chunks


# ---------- 3. Sentence-based ----------
def sentence_chunks(text, per_chunk=5, overlap=1):
    sentences = re.split(r"(?<=[.!?])\s+", text)
    step = per_chunk - overlap
    chunks = [" ".join(sentences[i:i + per_chunk]) for i in range(0, len(sentences), step)]
    return [c.strip() for c in chunks if c.strip()]


# ---------- 4. Structure-aware (Markdown headings) ----------
def heading_chunks(text, max_size=1500):
    sections = re.split(r"(?m)^(?=#{1,3} )", text)      # split before #, ##, ###
    chunks = []
    for sec in sections:
        if not sec.strip():
            continue
        if len(sec) <= max_size:
            chunks.append(sec.strip())
        else:                                           # section too long → split further
            chunks.extend(recursive_chunks(sec, size=max_size))
    return chunks


# ---------- 5. Semantic (split where the topic changes) ----------
def _embed(texts):
    return ollama.embed(model="nomic-embed-text", input=texts)["embeddings"]

def _cos(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

def semantic_chunks(text, threshold=0.6, max_size=1500):
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    if len(sentences) < 2:
        return sentences
    vecs = _embed(sentences)
    chunks, current = [], [sentences[0]]
    for i in range(1, len(sentences)):
        similar = _cos(vecs[i - 1], vecs[i]) >= threshold
        too_big = len(" ".join(current)) + len(sentences[i]) > max_size
        if similar and not too_big:
            current.append(sentences[i])
        else:
            chunks.append(" ".join(current))
            current = [sentences[i]]
    chunks.append(" ".join(current))
    return chunks


STRATEGIES = {
    "fixed": fixed_chunks,
    "recursive": recursive_chunks,
    "sentence": sentence_chunks,
    "heading": heading_chunks,
    "semantic": semantic_chunks,
}