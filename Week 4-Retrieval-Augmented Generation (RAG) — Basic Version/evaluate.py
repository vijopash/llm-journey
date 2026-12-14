from ask import retrieve, col

# (question, [keywords: ANY one appearing in the retrieved chunks counts as a hit])
# Copy keywords EXACTLY from your document. Replace these examples.
TESTS = [
    ("What does the document say about phishing?", ["phishing"]),
    ("What is recommended about multi-factor authentication?", ["multi-factor", "mfa"]),
    ("How is ransomware described?", ["ransomware"]),
    # add 8-10 specific ones
]

# Load all stored text once, to check that each keyword exists in the document at all
all_text = " ".join(col.get()["documents"]).lower()

hits_found = 0
for q, keywords in TESTS:
    # Sanity check: is the keyword even in the document?
    missing = [k for k in keywords if k.lower() not in all_text]
    if len(missing) == len(keywords):
        print(f"⚠️  BAD TEST (keyword not in document): {q}  -> {keywords}")
        continue

    results = retrieve(q, k=4)
    found = any(k.lower() in doc.lower() for doc, _, _ in results for k in keywords)
    hits_found += found
    print(("✅" if found else "❌"), q)

    if not found:
        print("   Retrieved instead:")
        for doc, m, dist in results:
            print(f"   - [p{m['page']} | {dist:.2f}] {doc[:100].replace(chr(10), ' ')}...")

print(f"\nRetrieval hit rate: {hits_found}/{len(TESTS)}")