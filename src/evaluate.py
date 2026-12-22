"""Step 7 (Week 2): the accuracy scorecard. This is your midterm.

Measures, overall and by question type:
  hit@k       was the gold page among the top k retrieved chunks?
  rr          reciprocal rank of the first correct chunk (its mean is the MRR)
  num_ok      does the answer contain the gold number? (numeric questions only)
  cite_ok     does "Source: p. N" name the gold page?

Usage:
    python src/evaluate.py
"""
import ast
import re

import numpy as np
import pandas as pd

from config import QUESTIONS_CSV, RESULTS_CSV


def _to_number(t):
    """'1,62,990' -> 162990.0, '(1,200)' -> -1200.0, anything unreadable -> None."""
    t = t.strip()
    negative = t.startswith("(") and t.endswith(")")
    t = re.sub(r"[()₹,\s]", "", t)
    try:
        v = float(t)
    except ValueError:
        return None
    return -v if negative else v


def hit_at_k(row, k):
    return row["gold_page"] in row["retrieved_pages"][:k]


def reciprocal_rank(row):
    pages = row["retrieved_pages"]
    return 1 / (pages.index(row["gold_page"]) + 1) if row["gold_page"] in pages else 0.0


def numbers_in(text):
    text = re.sub(r"Source:.*", "", text)                  # the cited page is not an answer
    text = re.sub(r"FY\s?\d{2,4}(-\d{2})?", "", text)       # nor is a fiscal-year label
    found = [_to_number(t) for t in re.findall(r"\(?[\d,]*\d(?:\.\d+)?\)?", text)]
    return [n for n in found if n is not None]


def numeric_match(row, rel_tol=0.001):
    gold = float(row["gold_answer"])
    return any(abs(n - gold) <= rel_tol * abs(gold) for n in numbers_in(row["model_answer"]))


def cited_page(text):
    m = re.search(r"Source:\s*p\.?\s*(\d+)", text)
    return int(m.group(1)) if m else None


def is_number(x):
    """True for gold answers like 162990, 162990.0 or -1200 (negative numbers count too)."""
    return str(x).strip().lstrip("-").replace(".", "", 1).isdigit()


def scorecard(results_csv=RESULTS_CSV, questions_csv=QUESTIONS_CSV):
    res = pd.read_csv(results_csv)
    res["retrieved_pages"] = res["retrieved_pages"].apply(ast.literal_eval)   # text -> list
    res = res.merge(pd.read_csv(questions_csv)[["id", "type"]], on="id")

    for k in (1, 3, 5):
        res[f"hit{k}"] = res.apply(hit_at_k, axis=1, k=k)
    res["rr"] = res.apply(reciprocal_rank, axis=1)
    res["cite_ok"] = res.apply(lambda r: cited_page(str(r["model_answer"])) == r["gold_page"], axis=1)

    numeric = res["gold_answer"].apply(is_number)
    res["num_ok"] = np.nan
    res.loc[numeric, "num_ok"] = res[numeric].apply(numeric_match, axis=1).astype(float)
    return res


if __name__ == "__main__":
    res = scorecard()
    cols = ["hit1", "hit3", "hit5", "rr", "num_ok", "cite_ok"]
    print(f"Questions evaluated: {len(res)}\n")
    print("OVERALL (rr column = MRR)")
    print(res[cols].mean().round(3).to_string())
    print("\nBY QUESTION TYPE")
    print(res.groupby("type")[cols].mean().round(3).to_string())
    print("\nWrong or uncited answers to study:")
    print(res.loc[~res["cite_ok"] | (res["num_ok"] == 0), ["id", "type", "gold_page", "retrieved_pages"]].to_string(index=False))
