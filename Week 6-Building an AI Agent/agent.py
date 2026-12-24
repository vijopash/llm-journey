"""Week 6: a small AI agent with a think -> act -> observe loop."""
import json
import os
from datetime import datetime

import requests
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
MEMORY_FILE = "memory.json"
LOG_FILE = "run_log.txt"
MAX_STEPS = 8  # safety limit so the loop can never run forever

SYSTEM_PROMPT = """You are a helpful research assistant agent.
Before calling a tool, say in one short sentence what you will do and why.
For research + email tasks: search_wikipedia, then save_summary, then draft_email.
Call one tool at a time and wait for its result. Only state facts found by your tools.
You can only draft emails, never send them. Use earlier conversation when relevant."""


def log(text):
    """Print to screen and also record in the log file."""
    line = f"[{datetime.now():%H:%M:%S}] {text}"
    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# ---------- TOOLS ----------
def search_wikipedia(query):
    r = requests.get(
        "https://en.wikipedia.org/w/api.php",
        params={"action": "query", "generator": "search", "gsrsearch": query,
                "gsrlimit": 1, "prop": "extracts", "exintro": 1,
                "explaintext": 1, "format": "json"},
        headers={"User-Agent": "week6-student-agent/1.0"},
        timeout=15,
    )
    r.raise_for_status()
    pages = r.json().get("query", {}).get("pages")
    if not pages:
        return "No results. Try a different query."
    page = next(iter(pages.values()))
    return f"Title: {page['title']}\n{page.get('extract', '')[:2000]}"


def save_summary(summary):
    with open("summary.txt", "w", encoding="utf-8") as f:
        f.write(summary)
    return "Summary saved to summary.txt"


def draft_email(to, subject, body):
    with open("email_draft.txt", "w", encoding="utf-8") as f:
        f.write(f"To: {to}\nSubject: {subject}\n\n{body}\n")
    return "Draft saved to email_draft.txt (not sent)"


TOOLS = {"search_wikipedia": search_wikipedia,
         "save_summary": save_summary,
         "draft_email": draft_email}


def schema(name, description, *params):
    """Describe a tool so the model knows when and how to call it."""
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object",
                       "properties": {p: {"type": "string"} for p in params},
                       "required": list(params)}}}


TOOL_SCHEMAS = [
    schema("search_wikipedia", "Look up a topic on Wikipedia.", "query"),
    schema("save_summary", "Save a short summary you have written.", "summary"),
    schema("draft_email", "Save an email draft. Does not send.",
           "to", "subject", "body"),
]


# ---------- MEMORY ----------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, encoding="utf-8") as f:
            return json.load(f)
    return [{"role": "system", "content": SYSTEM_PROMPT}]


def save_memory(messages):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2)


# ---------- AGENT LOOP ----------
def run_agent(client, messages, task):
    log(f"USER: {task}")
    messages.append({"role": "user", "content": task})

    for step in range(1, MAX_STEPS + 1):
        # THINK: the model decides what to do next
        msg = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOL_SCHEMAS,
        ).choices[0].message

        thought = getattr(msg, "reasoning", None) or msg.content
        if msg.tool_calls and thought:
            log(f"STEP {step} THINK: {thought}")

        entry = {"role": "assistant", "content": msg.content or ""}
        if msg.tool_calls:
            entry["tool_calls"] = [c.model_dump() for c in msg.tool_calls]
        messages.append(entry)

        if not msg.tool_calls:  # no tool needed, so the task is done
            log(f"FINAL ANSWER: {msg.content}")
            return msg.content

        for call in msg.tool_calls:
            name = call.function.name
            log(f"STEP {step} ACT: {name}({call.function.arguments})")
            try:  # ACT: our code runs the tool
                result = TOOLS[name](**json.loads(call.function.arguments))
            except Exception as e:
                result = f"Tool error: {e}"
            # OBSERVE: give the result back to the model
            log(f"STEP {step} OBSERVE: {result[:300]}")
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": result})

    log("Stopped: reached MAX_STEPS")


def main():
    client = Groq()  # reads GROQ_API_KEY from .env
    messages = load_memory()
    print("Type a task. 'reset' clears memory, 'exit' quits.")
    while True:
        task = input("\nYou: ").strip()
        if task.lower() == "exit":
            break
        if task.lower() == "reset":
            messages = [{"role": "system", "content": SYSTEM_PROMPT}]
            save_memory(messages)
            print("Memory cleared.")
            continue
        if task:
            checkpoint = len(messages)
            try:
                run_agent(client, messages, task)
                save_memory(messages)
            except Exception as e:
                del messages[checkpoint:]  # drop the half-finished turn
                log(f"API error: {e}. Please try again.")


if __name__ == "__main__":
    main()
