# python week7.py rag    -> makes rag_prompts.txt
# python week7.py score  -> accuracy from results.csv
import csv, sys
from difflib import SequenceMatcher

def read(name):
    with open(name, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def rag():
    examples = [r for r in read("data.csv") if r["split"] == "example"]
    with open("rag_prompts.txt", "w", encoding="utf-8") as out:
        for t in read("results.csv"):
            best = sorted(examples, key=lambda e: similarity(t["message"], e["message"]), reverse=True)[:3]
            out.write(f"--- {t['id']} ---\nLabels: reschedule, cancel, confirm, question.\n")
            for e in best:
                out.write(f'"{e["message"]}" -> {e["label"]}\n')
            out.write(f'Label this message, one word only: "{t["message"]}"\n\n')
    print("Saved rag_prompts.txt")

def score():
    rows = read("results.csv")
    for method in ("zero_shot", "few_shot", "rag"):
        if not all(r[method].strip() for r in rows):
            print(f"{method}: not filled yet")
            continue
        wrong = [r for r in rows if r[method].strip().lower() != r["true_label"]]
        print(f"{method}: {len(rows) - len(wrong)}/{len(rows)}")
        for r in wrong:
            print(f"   {r['id']}. {r['message']} -> {r[method]} (correct: {r['true_label']})")

if __name__ == "__main__":
    {"rag": rag, "score": score}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print("use: rag or score"))()
