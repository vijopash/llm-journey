# Week 5 Notes

## Main idea
- **LangChain** is a framework that gives ready-made parts (loader, splitter, vector DB, prompt, model) so I don't write everything by hand.
- **Function calling** means the model asks my code to run a function. The model only decides *which* function and *what* inputs. My code runs it and gives the result back.

## rag_langchain.py
**What it does:** answers my questions using only the documents in the `data/` folder.

**Why:** to rebuild my Week 4 RAG using LangChain and compare it with raw code.

**Flow:**
1. Load the PDF/text files
2. Split them into small chunks
3. Convert chunks to embeddings and store them in ChromaDB
4. Find the 5 chunks closest to my question
5. Send those chunks plus my question to the model
6. Print the answer

If the answer isn't in the documents, it should say "I don't know".

## function_calling_raw.py
**What it does:** gives the model 3 tools (calculator, order lookup, weather) and lets it choose which one to use for each question.

**Why:** to learn how tool calling really works without any framework.

**Key points:**
- The `tools` list describes each tool to the model.
- The `AVAILABLE` dict connects tool names to my real functions.
- The `run()` loop keeps going until the model gives a final answer.
- `max_steps` stops it from looping forever.
- `try/except` handles wrong arguments from the model.
- A normal question like "tell me a joke" needs no tool.

## function_calling_lc.py
**What it does:** same tool-calling idea, but with LangChain.

**Why:** to see how `@tool` builds the schema automatically from the function and its docstring, so I write much less code.

**Note:** I still run the tools myself and send the result back as a `ToolMessage`.

## requirements.txt
List of packages to install with `pip install -r requirements.txt`.

## Quick comparison
| Raw code | LangChain |
|----|----|
| Control | Full, I see every step | Less, parts are hidden |
| Code size | Longer | Shorter |
| Best for | Learning how it works | Building faster |
