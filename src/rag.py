"""Compares fixed-size and structure-aware chunking with BM25 retrieval."""
import json, math, re, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parents[1]
tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())

def fixed(name, text, size=200):
    return [f"{name} {text[i:i + size]}" for i in range(0, len(text), 150)]

def structured(name, text):
    lines = text.splitlines()
    header = next(l for l in lines if l.startswith("| Metric"))
    return [f"{name} {header}\n{l}" for l in lines if l.startswith("| ") and l != header]

def bm25(query, chunks, k=5):
    docs = [collections.Counter(tok(c)) for c in chunks]
    avg = sum(sum(d.values()) for d in docs) / len(docs)
    df = collections.Counter(t for d in docs for t in d)
    def score(d):
        n = sum(d.values())
        return sum(math.log(1 + (len(docs) - df[t] + .5) / (df[t] + .5)) * d[t] * 2.5
                   / (d[t] + 1.5 * (.25 + .75 * n / avg)) for t in tok(query) if t in d)
    return sorted(range(len(chunks)), key=lambda i: -score(docs[i]))[:k]

def evaluate(chunker):
    chunks = [(p.stem, c) for p in sorted((ROOT / "data/docs").glob("*.md"))
              for c in chunker(p.stem, p.read_text())]
    misses, qs = [], [json.loads(l) for l in open(ROOT / "data/questions.jsonl")]
    for q in qs:
        top = [chunks[i] for i in bm25(q["q"], [c for _, c in chunks])]
        row = re.compile(rf"\| {re.escape(q['metric'])} \| \d{{3}} \| \d{{3}} \|")
        # hit = a top chunk from the right company holds the whole table row
        if not any(d == q["doc"] and row.search(c) for d, c in top):
            misses.append(q["q"])
    return {"questions": len(qs), "recall_at_5": round(1 - len(misses) / len(qs), 3), "misses": misses}

if __name__ == "__main__":
    out = {f.__name__: evaluate(f) for f in (fixed, structured)}
    (ROOT / "output").mkdir(exist_ok=True)
    (ROOT / "output/results.json").write_text(json.dumps(out, indent=2))
    print({k: v["recall_at_5"] for k, v in out.items()})
