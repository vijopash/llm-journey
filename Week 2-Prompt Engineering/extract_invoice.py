import json
import re

from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()  # reads GEMINI_API_KEY from environment
MODEL = "gemini-3.5-flash-lite"


SYSTEM = """You extract data from invoice-like text.
Return ONLY a JSON object with exactly these keys:
{"name": string|null, "date": "YYYY-MM-DD"|null, "city": string|null, "country": string|null, "technologies": string|null, "features": string|null, "category": string|null, "location": string|null, "word_count": string&num|null, "language": string|null, "chalanges": string|null, "sentimate analysis": string|null}
Rules: no explanations, no markdown fences. If a field is missing, use null. Never guess."""

REQUIRED_KEYS = {"name", "date", "city" , "country" , "technologies" , "features" , "category" , "location" , "word_count" , "language" , "chalanges" , "sentimate analysis"}


def parse_json(raw: str) -> dict:
    """Strip ```json fences if the model added them, then parse."""
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    return json.loads(raw)


def extract(text: str, retries: int = 2) -> dict:
    last_error = None
    for _ in range(retries + 1):
        resp = client.models.generate_content(
            model=MODEL,
            contents=text,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM,
                temperature=0,
                response_mime_type="application/json",
            )
        )
        try:
            data = parse_json(resp.text)
            missing = REQUIRED_KEYS - data.keys()
            if missing:
                raise ValueError(f"missing keys: {missing}")
            return data
        except (json.JSONDecodeError, ValueError) as e:
            last_error = e  # retry
    raise RuntimeError(f"Could not get valid JSON: {last_error}")


if __name__ == "__main__":
    with open("Artical.txt","r",encoding="utf-8") as f:
        content=f.read()

    samples = [block.strip() for block in content.split("\n\n") if block.strip()]

    results = []
    for s in samples:
        out = extract(s)
        results.append({"input" : s, "Output" : out})
        print(json.dumps(out, indent=2))

    with open("extraction_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
