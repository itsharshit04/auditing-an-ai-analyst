# Assignment 1: Report Detective

An interactive, auto-graded assignment in three parts. It takes about an hour and uses everything from Week 1: finance terms, the traps, strings, regex and functions. Keep your finished notebook, because it goes into your midterm submission.

## Part A: Spot the Trap (30 minutes, no coding)

For each scenario, write your answer on paper first. Then open the answer and mark yourself. 5 or more correct means you are ready for Part B. Fewer than 5? Reread `notes/01_finance_terms.md` and `notes/03_traps.md`.

<details><summary><b>A1.</b> A table header says "₹ in lakh" and the revenue row shows 1,24,560. What is the revenue in ₹ crore?</summary>

1 crore = 100 lakh, so 1,24,560 lakh = **1,245.6 crore**. A system that reads the number as crore is off by a factor of 100. (Trap 1)
</details>

<details><summary><b>A2.</b> A question reads "What was the company's revenue in 2024?" Why is it a bad gold question? Rewrite it.</summary>

"2024" could mean FY24 (April 2023 to March 2024), FY25 (which covers most of calendar 2024) or the calendar year. The scope and unit are missing too. A better version: "What was the consolidated revenue from operations for FY24 (1 April 2023 to 31 March 2024), in ₹ crore?" (Trap 2)
</details>

<details><summary><b>A3.</b> You asked for <b>standalone</b> revenue. The model answers "₹2,40,000 crore. Source: p. 130", and page 130 is the consolidated P&L. Is the answer right?</summary>

Treat it as wrong. The number may be a real number from the report, but it answers a different question. The citation is your clue: check which statement the cited page belongs to. (Trap 3)
</details>

<details><summary><b>A4.</b> Text extraction gives you the line <code>Total income 2,41,500 2,19,200</code>. Which number is FY25?</summary>

The line alone does not tell you. In most Indian reports the current year is the left column, but the **header** decides, and flat text extraction lost the header. This is why tables are hard for RAG. (Trap 4)
</details>

<details><summary><b>A5.</b> The model cites "Source: p. 142". A human finds the page whose printed number is 142 and confirms the figure. Your code says that page is PDF page 150. Is the citation correct under our project's convention?</summary>

No. In this project we cite the **PDF position**, so the correct citation is p. 150. A citation that uses the printed number is wrong here, even though a human would accept it. (Trap 6)
</details>

<details><summary><b>A6.</b> A row reads <code>Exceptional items (1,200) 950</code>. What are the two values?</summary>

−1,200 and +950. Brackets mean negative. (Trap 7)
</details>

<details><summary><b>A7.</b> PAT is ₹18 crore and revenue from operations is ₹120 crore. What is the net profit margin?</summary>

18 ÷ 120 × 100 = **15%**.
</details>

## Part B: Code, the Report Detective toolkit (90 minutes)

You write 7 small helper functions that you reuse in Weeks 2 to 4. A checker runs 19 tests and tells you which ones fail.

1. Open [Google Colab](https://colab.research.google.com) and create a new notebook (or work locally).
2. **Cell 1:** paste `starter.py` and replace every `# TODO` with your own code.
3. **Cell 2:** paste `checker.py` and run it. Re-run it after each fix.
4. Your goal is **19/19**.

From a terminal instead:

```bash
cd week1/assignment1_report_detective
python -c "exec(open('starter.py').read()); exec(open('checker.py').read())"
```

**Ground rules:** you may use the Python docs, [regex101.com](https://regex101.com) and web search. Don't paste in a ready-made solution. The point is to practise, and the checker tells you honestly whether yours works.

### Cell 1: starter code

```py
import re
from datetime import date

# ---------- Part B: fill in the 7 functions below, then run the checker cell ----------

def parse_indian_number(s):
    """'1,24,560' -> 124560.0 | '(1,200)' -> -1200.0 | '₹ 2,41,500' -> 241500.0 | '-' or '—' -> 0.0"""
    # TODO
    raise NotImplementedError

def to_crore(value, unit):
    """Convert to ₹ crore. unit is one of: 'lakh', 'crore', 'million', 'billion', 'lakh crore'.
    1 crore = 100 lakh = 10 million. Return a float."""
    # TODO
    raise NotImplementedError

def yoy_growth(this_year, last_year):
    """Percentage growth, rounded to 2 decimals. Return None if last_year is 0."""
    # TODO
    raise NotImplementedError

def net_margin(pat, revenue):
    """PAT / Revenue * 100, rounded to 2 decimals."""
    # TODO
    raise NotImplementedError

def debt_to_equity(borrowings, equity):
    """Borrowings / Equity, rounded to 2 decimals."""
    # TODO
    raise NotImplementedError

def fiscal_year(d):
    """Take a datetime.date and return the Indian fiscal year label.
    date(2025, 3, 31) -> 'FY25'   date(2025, 4, 1) -> 'FY26'   (FY runs 1 April to 31 March)"""
    # TODO
    raise NotImplementedError

def read_row(line):
    """A flattened table row looks like: 'Revenue from operations 2,40,000 2,18,000'.
    Return (label, current_year, previous_year) where the two numbers are the LAST two numbers in the line.
    Numbers can be negative, written as (1,200).  Example:
    'Other income 1,500 (200)' -> ('Other income', 1500.0, -200.0)"""
    # TODO
    raise NotImplementedError
```

### Cell 2: checker code (do not edit)

```py
# ---------- Checker cell: paste this AFTER your functions. Do not edit. ----------
def _t(name, fn, expected, *args):
    try:
        got = fn(*args)
        ok = (abs(got - expected) < 1e-6) if isinstance(expected, float) and isinstance(got, (int, float)) else got == expected
    except Exception as e:
        got, ok = f"{type(e).__name__}: {e}", False
    print(("✅" if ok else "❌"), f"{name}{args}", "" if ok else f"-> got {got!r}, expected {expected!r}")
    return ok

def check():
    results = [
        _t("parse_indian_number", parse_indian_number, 124560.0, "1,24,560"),
        _t("parse_indian_number", parse_indian_number, -1200.0, "(1,200)"),
        _t("parse_indian_number", parse_indian_number, 241500.0, "₹ 2,41,500"),
        _t("parse_indian_number", parse_indian_number, 0.0, "—"),
        _t("to_crore", to_crore, 25.0, 2500, "lakh"),
        _t("to_crore", to_crore, 100.0, 1000, "million"),
        _t("to_crore", to_crore, 500000.0, 5, "lakh crore"),
        _t("to_crore", to_crore, 7.5, 7.5, "crore"),
        _t("yoy_growth", yoy_growth, 12.0, 112, 100),
        _t("yoy_growth", yoy_growth, -9.09, 100, 110),
        _t("yoy_growth", yoy_growth, None, 50, 0),
        _t("net_margin", net_margin, 15.0, 15, 100),
        _t("debt_to_equity", debt_to_equity, 0.5, 50, 100),
        _t("fiscal_year", fiscal_year, "FY25", date(2025, 3, 31)),
        _t("fiscal_year", fiscal_year, "FY26", date(2025, 4, 1)),
        _t("fiscal_year", fiscal_year, "FY24", date(2023, 12, 15)),
        _t("read_row", read_row, ("Revenue from operations", 240000.0, 218000.0), "Revenue from operations 2,40,000 2,18,000"),
        _t("read_row", read_row, ("Other income", 1500.0, -200.0), "Other income 1,500 (200)"),
        _t("read_row", read_row, ("Note 12 Finance costs", 3420.0, 3150.0), "Note 12 Finance costs 3,420 3,150"),
    ]
    score = sum(results)
    print(f"\nScore: {score}/{len(results)}", "🎉 All passed!" if score == len(results) else "— fix the ❌ ones and run check() again")

check()
```

### Stuck? Open one hint at a time

<details><summary>Hint: <code>parse_indian_number</code></summary>

`float()` can't read commas, so remove them first (and the ₹ sign and spaces). A string wrapped in brackets means a negative number. Treat `-`, `–`, `—` and an empty string as 0.
</details>

<details><summary>Hint: <code>to_crore</code></summary>

Build a dictionary that maps each unit to "how many crore is one of this unit". For example, 1 lakh = 0.01 crore. Work out the others from: 1 crore = 100 lakh = 10 million, and 1 lakh crore = 100,000 crore.
</details>

<details><summary>Hint: <code>yoy_growth</code>, <code>net_margin</code>, <code>debt_to_equity</code></summary>

These are the formulas from `notes/01_finance_terms.md`. Use `round(x, 2)`. For `yoy_growth`, check for `last_year == 0` before dividing.
</details>

<details><summary>Hint: <code>fiscal_year</code></summary>

A date in April or later belongs to the fiscal year that **ends next calendar year**. Use `d.month >= 4`. For the label, use `year % 100` and the format `:02d`, so that 2005 becomes "05".
</details>

<details><summary>Hint: <code>read_row</code></summary>

Use `re.finditer(r"\(?[\d,]+\)?", line)` to get every number-like piece, along with its position through `match.start()`. The last two matches are your two values. The label is everything before the second-to-last match. Reuse `parse_indian_number` for the conversion.
</details>

## Part C: Stretch goals (optional)

- [ ] Make `read_row` ignore a trailing percentage column such as `12.5%`.
- [ ] Write `detect_unit(header_text)` that finds "in crore", "in lakh" or "in million" in a table header and returns the unit, or `None` if there is none.
- [ ] Write `is_balanced(assets, equity, liabilities, tol=0.5)` that applies sanity check 1 from `notes/02_report_anatomy.md`.

**Save your work.** Save the notebook with the checker output visible (19/19). Add it to your repo or Notion page now. It goes into the midterm submission.
