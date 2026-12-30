"""Writes synthetic financial reports and questions. All figures are invented."""
import json, random, pathlib
root = pathlib.Path(__file__).resolve().parents[1] / "data"
(root / "docs").mkdir(parents=True, exist_ok=True)
rng = random.Random(7)
metrics = ["Revenue", "Gross profit", "Operating cost", "Net income", "Cash balance",
           "Capital spend", "Marketing cost", "Payroll", "Inventory", "Receivables"]
questions = []
for company in ["Asterly", "Brimwood", "Corvane", "Dunmere", "Elmstra", "Fernlow", "Garrowby", "Hollin"]:
    lines = [f"# {company} annual report (synthetic)", "",
             "Amounts are in INR crore.", "", "| Metric | FY2024 | FY2025 |", "|---|---|---|"]
    values = {m: (rng.randint(100, 999), rng.randint(100, 999)) for m in metrics}
    lines += [f"| {m} | {a} | {b} |" for m, (a, b) in values.items()]
    (root / "docs" / f"{company.lower()}.md").write_text("\n".join(lines) + "\n")
    for m in rng.sample(metrics, 5):
        year = rng.choice([0, 1])
        questions.append({"q": f"What was {company} {m.lower()} in FY{2024 + year}?",
                          "doc": company.lower(), "metric": m, "answer": str(values[m][year])})
(root / "questions.jsonl").write_text("".join(json.dumps(q) + "\n" for q in questions))
