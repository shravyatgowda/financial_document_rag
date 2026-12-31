"""Score 30 new questions with the synonym map unchanged.  Run: PYTHONPATH=src python -m rag.evaluate_unseen"""
import csv, json
from . import evaluate as ev
from .retriever import Retriever

def main():
    rows = list(csv.DictReader(open(ev.ROOT / "data" / "unseen_qa_pairs.csv", encoding="utf-8")))
    retriever = Retriever(ev.ROOT / "data" / "raw")
    results = {}
    for name, flt, exp in (("baseline_no_filter", False, False), ("metadata_filter", True, False),
                           ("metadata_filter_plus_query_expansion", True, True)):
        ev.CFG = name
        results[name] = ev.run(retriever, rows, flt, exp)[0]
    (ev.OUT / "eval_unseen.json").write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
