"""Step 6 (Week 2): run the analyst on every gold question and save the results.

Usage:
    python src/run_baseline.py
"""
import pandas as pd

from answer import Analyst
from config import QUESTIONS_CSV, RESULTS_CSV

if __name__ == "__main__":
    df = pd.read_csv(QUESTIONS_CSV)
    analyst = Analyst()
    rows = []
    for _, r in df.iterrows():
        reply, hits = analyst.answer(r["question"])
        rows.append({
            "id": r["id"],
            "question": r["question"],
            "gold_answer": r["gold_answer"],
            "gold_page": r["page"],
            "model_answer": reply,
            "retrieved_pages": [h["page"] for h in hits],
        })
        print(r["id"], "done")

    RESULTS_CSV.parent.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(RESULTS_CSV, index=False)
    print("Saved", RESULTS_CSV)
