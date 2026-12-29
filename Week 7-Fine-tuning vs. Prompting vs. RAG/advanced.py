# python advanced.py prompt           -> makes hard_prompt.txt and hard_rag_prompt.txt
# python advanced.py score reply.txt  -> scores a pasted AI reply
import csv, random, re, sys
from difflib import SequenceMatcher

LABELS = ["reschedule", "cancel", "confirm", "question"]
HEAD = "Label each patient message as reschedule, cancel, confirm or question.\nReply as: number, label. No explanation.\n\n"

def read(name):
    with open(name, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def prompt():
    tests = read("hard.csv")
    random.Random(7).shuffle(tests)
    with open("hard_prompt.txt", "w", encoding="utf-8") as f:
        f.write(HEAD + "".join(f"{t['id']}. {t['message']}\n" for t in tests))
    examples = [r for r in read("data.csv") if r["split"] == "example"]
    with open("hard_rag_prompt.txt", "w", encoding="utf-8") as f:
        f.write(HEAD)
        for t in tests:
            key = lambda e: SequenceMatcher(None, t["message"].lower(), e["message"].lower()).ratio()
            for e in sorted(examples, key=key, reverse=True)[:3]:
                f.write(f'Example: "{e["message"]}" -> {e["label"]}\n')
            f.write(f"{t['id']}. {t['message']}\n\n")
    print("Saved hard_prompt.txt and hard_rag_prompt.txt")

def score(path):
    with open(path, encoding="utf-8-sig") as f:
        found = re.findall(r"^\W*(\d+)\W+(reschedule|cancel|confirm|question)", f.read(), re.I | re.M)
    got = {i: label.lower() for i, label in found}
    tests = read("hard.csv")
    wrong = [t for t in tests if got.get(t["id"]) != t["label"]]
    print(f"Accuracy: {len(tests) - len(wrong)}/{len(tests)}")
    for label in LABELS:
        group = [t for t in tests if t["label"] == label]
        print(f"  {label:11} {sum(got.get(t['id']) == label for t in group)}/{len(group)}")
    for t in wrong:
        print(f"{t['id']}. {t['message']} -> {got.get(t['id'], 'missing')} (correct: {t['label']})")

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["prompt"]:
        prompt()
    elif len(args) == 2 and args[0] == "score":
        score(args[1])
    else:
        print("use: prompt  or  score reply.txt")
