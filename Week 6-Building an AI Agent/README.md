# Week 6: AI Agent

A research agent that looks up a topic, summarizes it and drafts an email.

## Run
1. `pip install -r requirements.txt`
2. Create `.env` containing `GROQ_API_KEY=your_key`
3. `python agent.py`

## How it works
Think (model picks a tool) -> Act (code runs it) -> Observe (result goes back) -> repeat.

Tools: `search_wikipedia`, `save_summary`, `draft_email` (draft only).

Memory: the message history is kept in `memory.json`.

Example run: see `run_log.txt`.
