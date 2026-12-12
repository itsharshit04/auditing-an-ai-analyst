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
