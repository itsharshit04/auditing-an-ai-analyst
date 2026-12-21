# Steps 6 and 7: Run on every question, then measure

## Step 6: Run it on your whole question set

Run your pipeline on every question in `questions.csv` and save the results. This file is the input for Week 3.

```py
import pandas as pd

df = pd.read_csv("questions.csv")
rows = []

for _, r in df.iterrows():
    reply, hits = answer(r["question"])
    rows.append({
        "id": r["id"],
        "question": r["question"],
        "gold_answer": r["gold_answer"],
        "gold_page": r["page"],
        "model_answer": reply,
        "retrieved_pages": [h["page"] for h in hits],
    })

results = pd.DataFrame(rows)
results.to_csv("baseline_results.csv", index=False)
print(results.head())
```

| Code | What it does |
| --- | --- |
| `df.iterrows()` | Loops through the question table one row at a time. |
| `r["question"]` | Reads the question from the current row. |
| `[h["page"] for h in hits]` | Records which pages were retrieved, so you can check whether the correct page was among them. |
| `results.to_csv(...)` | Saves everything. Never lose a run. |

As a script: `python src/run_baseline.py` (saves `results/baseline_results.csv`).

---

## Step 7: Measuring retrieval and answers

Reading five answers by eye does not scale. Now that `baseline_results.csv` exists, put numbers on how well the system does. You need two kinds of numbers: did retrieval **find the right page**, and did the answer contain **the right number**.

### Retrieval: Hit@k and MRR

```py
import pandas as pd, ast

res = pd.read_csv("baseline_results.csv")
# retrieved_pages was saved as text like "[142, 38, 7]", so turn it back into a list
res["retrieved_pages"] = res["retrieved_pages"].apply(ast.literal_eval)

def hit_at_k(row, k):
    return row["gold_page"] in row["retrieved_pages"][:k]

def reciprocal_rank(row):
    pages = row["retrieved_pages"]
    return 1 / (pages.index(row["gold_page"]) + 1) if row["gold_page"] in pages else 0.0

for k in [1, 3, 5]:
    print(f"Hit@{k}:", round(res.apply(hit_at_k, axis=1, k=k).mean(), 3))
print("MRR:", round(res.apply(reciprocal_rank, axis=1).mean(), 3))
```

| Code | What it does |
| --- | --- |
| `ast.literal_eval` | Safely turns the text `"[142, 38]"` back into a Python list. |
| `row["gold_page"] in row["retrieved_pages"][:k]` | True if the correct page is among the first k retrieved chunks. |
| `pages.index(...) + 1` | The rank of the first correct chunk (rank 1 is the best). |
| `.apply(..., axis=1)` | Runs the function on every row of the table. |

> ⚠️ For questions that need two pages (a comparison), use the more important page as `gold_page` for now. A rank here counts **chunks**, so one page can appear several times.

### Answers: does the number match?

Compare **numbers**, never strings (remember the comma styles from Week 1). This reuses `parse_indian_number` from Assignment 1.

```py
import re
# from toolkit import parse_indian_number   # your Assignment 1 function, saved in src/toolkit.py

def numbers_in(text):
    text = re.sub(r"Source:.*", "", text)               # drop the citation, so the page number isn't read as an answer
    text = re.sub(r"FY\s?\d{2,4}(-\d{2})?", "", text)   # drop fiscal-year labels like FY25 or FY2024-25
    return [parse_indian_number(t) for t in re.findall(r"\(?[\d,]*\d(?:\.\d+)?\)?", text)]

def numeric_match(row, rel_tol=0.001):
    gold = float(row["gold_answer"])
    return any(abs(n - gold) <= rel_tol * abs(gold) for n in numbers_in(row["model_answer"]))

numeric_rows = res[res["gold_answer"].apply(lambda x: str(x).replace(".", "", 1).isdigit())]
print("Numeric accuracy:", round(numeric_rows.apply(numeric_match, axis=1).mean(), 3))
```

> 💡 **Two honest limits.** (1) A matching number with the wrong unit still passes, so spot-check the unit words ("crore", "lakh") by eye for now. (2) Percentages need a looser tolerance: use `rel_tol=0.01`. Week 3 builds a stricter checker.

### Citation accuracy and your midterm scorecard

There is a third thing to measure: did the answer cite the **right page**? Then put everything in one table, overall and by question type. This table **is** your midterm.

```py
import numpy as np

q = pd.read_csv("questions.csv")[["id", "type"]]
res = res.merge(q, on="id")                      # bring in the question type

def cited_page(text):
    m = re.search(r"Source:\s*p\.?\s*(\d+)", text)
    return int(m.group(1)) if m else None         # None if the model gave no citation

res["hit5"] = res.apply(hit_at_k, axis=1, k=5)
res["rr"] = res.apply(reciprocal_rank, axis=1)
res["cite_ok"] = res.apply(lambda r: cited_page(r["model_answer"]) == r["gold_page"], axis=1)

# numeric accuracy only makes sense for rows whose gold answer is a number
is_num = res["gold_answer"].apply(lambda x: str(x).replace(".", "", 1).isdigit())
res["num_ok"] = np.nan
res.loc[is_num, "num_ok"] = res[is_num].apply(numeric_match, axis=1).astype(float)

print("OVERALL")
print(res[["hit5", "rr", "cite_ok", "num_ok"]].mean().round(3))
print("\nBY QUESTION TYPE")
print(res.groupby("type")[["hit5", "rr", "cite_ok", "num_ok"]].mean().round(3))
```

| Column | What it measures |
| --- | --- |
| `hit5` | Share of questions where the gold page was among the top 5 chunks (retrieval) |
| `rr` | Reciprocal rank. Its average is the MRR (retrieval quality) |
| `num_ok` | Share of numeric questions where the answer contains the gold number (answer accuracy). Text questions show as blank. |
| `cite_ok` | Share of questions where the cited page equals the gold page (citation accuracy) |

> ⚠️ `cite_ok` is False when the model gives no citation or writes the page in a different format. Check a few rows by eye before you trust the number. If the prompt you use asks for "Source: p. N", most answers will match the pattern.

## The same measuring code as a script

[`src/evaluate.py`](../../src/evaluate.py) does all of this (Hit@1, Hit@3, Hit@5, MRR, numeric accuracy, citation accuracy, overall and by question type) and prints the list of answers to study:

```bash
python src/evaluate.py
```

It was checked against a small hand-calculated example. Its number parser is a self-contained version, so it runs without your Assignment 1 file; you can swap in your own `parse_indian_number`.

---

Next: [09_experiments.md](09_experiments.md)
