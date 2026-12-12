# 7. A Light Intro to Pandas

Because our question set is a **table** (id, question, answer, page...), and Python alone is not very good at handling tables, `pandas` makes table operations easy.

A pandas **DataFrame** is like a spreadsheet: rows and columns, but inside Python. For us, each row is one question.

| id | question | company | fiscal_year | gold_answer | unit | page |
| --- | --- | --- | --- | --- | --- | --- |
| Q001 | Consolidated revenue from operations in FY25? | Infosys | FY25 | 162990 | ₹ crore | 142 |
| Q002 | Standalone PAT in FY25? | TCS | FY25 | 48000 | ₹ crore | 130 |
| Q003 | Debt-to-equity ratio at March 2025? | Reliance | FY25 | 0.35 | ratio | 188 |

*(illustrative values)*

Here are the only pandas commands you need this week. They are also in [`../code/05_pandas_basics.py`](../code/05_pandas_basics.py).

```py
import pandas as pd

# Load a CSV file into a DataFrame
df = pd.read_csv("questions.csv")

# See the first 5 rows
print(df.head())

# How many rows and columns?
print(df.shape)

# Select one column
print(df["question"])

# Filter rows: only FY25 questions
print(df[df["fiscal_year"] == "FY25"])

# Count questions per company
print(df["company"].value_counts())

# Save back to CSV
df.to_csv("questions.csv", index=False)
```

> **That's it for pandas this week.** In Week 2 we use it to run your system on every question and store the results. For now, just get comfortable with `read_csv`, `head()`, selecting columns and filtering.

## A few more pandas moves (used in Weeks 2 and 3)

```py
# text → numbers; values that can't be converted become NaN (blank)
df["gold_answer"] = pd.to_numeric(df["gold_answer"], errors="coerce")

print(df.isna().sum())                        # how many blanks in each column?
print(df.sort_values("page").head())          # sort by page number
print(df.groupby("company")["id"].count())    # questions per company
df["is_numeric"] = df["type"].isin(["numeric", "comparison", "ratio"])   # a new column
```

> If your gold answers are saved like `1,24,560`, `to_numeric` turns them into NaN. Either save plain numbers (`124560`) in the CSV, or apply the `parse_indian_number` function you write in Assignment 1: `df["gold_answer"].apply(parse_indian_number)`. Text questions keep a short phrase as their gold answer, so only convert the numeric rows.

## Quality checks for your question set

Run these every time you edit `questions.csv`. They take seconds and catch embarrassing mistakes.

```py
assert df["id"].is_unique, "duplicate ids"
assert df["page"].notna().all(), "every question needs a page"
print(df["type"].value_counts())       # do you have all 5 types?
print(df["company"].value_counts())    # at least 2 companies?
```
