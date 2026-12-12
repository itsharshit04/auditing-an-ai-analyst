"""Week 1, Section 7: pandas basics and quality checks for your question set.

Run on the sample file:   python week1/code/05_pandas_basics.py
Run on your own file:     python week1/code/05_pandas_basics.py questions.csv
"""
import sys

import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_questions.csv"

print("--- Load, look, select, filter, count ---")
df = pd.read_csv(path)
print(df.head())                              # first 5 rows
print(df.shape)                               # (rows, columns)
print(df["question"])                         # one column
print(df[df["fiscal_year"] == "FY25"])        # only FY25 questions
print(df["company"].value_counts())           # questions per company

print("\n--- A few more moves ---")
df["gold_answer"] = pd.to_numeric(df["gold_answer"], errors="coerce")   # text -> number, else NaN
print(df.isna().sum())                        # blanks per column (text answers become NaN)
print(df.sort_values("page").head())
print(df.groupby("company")["id"].count())
df["is_numeric"] = df["type"].isin(["numeric", "comparison", "ratio"])
print(df[["id", "type", "is_numeric"]])

print("\n--- Quality checks (run these every time you edit questions.csv) ---")
assert df["id"].is_unique, "duplicate ids"
assert df["page"].notna().all(), "every question needs a page"
print(df["type"].value_counts())              # do you have all 5 types?
print(df["company"].value_counts())           # at least 2 companies?
print("All checks passed.")
