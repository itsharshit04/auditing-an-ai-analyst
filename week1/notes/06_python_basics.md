# 5. Python Basics You Actually Need

> **Before reading this section:** watch the Python basics video. It covers these concepts with great examples. Come back here after watching it.
>
> https://www.youtube.com/watch?v=UrsmFxEIp5k&t=22472s
>
> Or if you would like to read: https://www.w3schools.com/python/

We need 10 small Python ideas for this project. Every snippet below is also in one runnable file: [`../code/01_python_basics.py`](../code/01_python_basics.py).

---

## Variables: storing information

A variable is a named box that holds a value. You can change what's inside it.

```py
company = "Infosys"
revenue_fy24 = 153670      # ₹ crore (illustrative number)
revenue_fy25 = 162990      # ₹ crore (illustrative number)

growth = (revenue_fy25 - revenue_fy24) / revenue_fy24 * 100
print(growth)              # 6.07...
print(round(growth, 2))    # 6.07
```

> In the real project, every number must come from the PDF.

---

## Lists: storing many values

A list holds multiple values in order. Think of it as a column of numbers from a table.

```py
# Revenue of a company over 5 years (₹ crore, illustrative)
revenues = [121641, 146767, 153670, 162990, 175000]

print(revenues[0])      # 121641 (first year)
print(revenues[-1])     # 175000 (last year)
print(len(revenues))    # 5
revenues.append(190000) # add a new value at the end
```

---

## Dictionaries: storing labelled information

A dictionary stores data as **key: value** pairs. This is how we will store every question and every page of a report.

```py
question = {
    "id": "Q001",
    "question": "What was the consolidated revenue from operations in FY25?",
    "company": "Infosys",
    "fiscal_year": "FY25",
    "gold_answer": 162990,
    "unit": "₹ crore",
    "page": 142,
}

print(question["company"])        # Infosys
print(question["page"])           # 142
question["page"] = 143            # change a value
```

A **list of dictionaries** is how we hold many questions (or many pages):

```py
pages = [
    {"page": 1, "text": "Annual Report 2024-25 ..."},
    {"page": 2, "text": "Contents ..."},
]
print(pages[1]["text"])           # Contents ...
```

---

## Loops: repeating an action

A loop runs the same code for every item. We will loop over pages, chunks and questions all the time.

```py
for year, rev in zip(["FY23", "FY24", "FY25"], [146767, 153670, 162990]):
    print(year, "→", rev)

# FY23 → 146767
# FY24 → 153670
# FY25 → 162990
```

`enumerate` gives you the position along with the item. It is handy for page numbers:

```py
for i, page in enumerate(pages):
    print(i, page["page"])   # position starts at 0, but page numbers start at 1!
```

> **Classic bug alert:** Python counts from **0**, but PDF page numbers start from **1**. Page 142 in the PDF is position 141 in Python.

---

## Functions: reusable actions

A function is a reusable block of code that does one thing. You give it inputs, it gives back an output.

```py
def yoy_growth(this_year, last_year):
    return (this_year - last_year) / last_year * 100

print(yoy_growth(162990, 153670))   # 6.06...
```

---

## Importing libraries: using other people's code

Libraries are collections of pre-written tools. Instead of writing a PDF reader from scratch, we import one.

```py
import pdfplumber      # reads PDFs, text and tables
import json            # saves and loads data files
import pandas as pd    # for organising data in tables
from pathlib import Path   # for working with files and folders
```

---

## Strings: cleaning text

PDF text is messy. These string tools clean it up.

```py
s = "  Revenue from operations   2,40,000  "
print(s.strip())                     # removes spaces at both ends
print(s.split())                     # ['Revenue', 'from', 'operations', '2,40,000']
print("2,40,000".replace(",", ""))   # 240000
print("revenue" in s.lower())        # True: lower() makes matching case-insensitive
```

## f-strings: building text with values inside

```py
company, fy, rev = "Infosys", "FY25", 162990
print(f"{company} {fy}: ₹{rev:,} crore")   # Infosys FY25: ₹162,990 crore
```

> Look at the output. Python's `:,` uses **Western** grouping (162,990), not Indian grouping (1,62,990). Neither is wrong for a computer, but this mismatch is exactly what trips up string comparisons. In Week 3, always compare **numbers**, never strings.

## Regular expressions: finding patterns in text

A regular expression (regex) describes a pattern. `re.findall` returns every piece of text that matches it.

```py
import re

line = "Revenue from operations 2,40,000 2,18,000"
print(re.findall(r"[\d,]+", line))   # ['2,40,000', '2,18,000']
```

| Piece | Meaning |
| --- | --- |
| `\d` | any digit from 0 to 9 |
| `[\d,]` | any one character that is a digit or a comma |
| `+` | one or more of the previous thing |
| `\(?` | an optional opening bracket, for negatives like (1,200) |

Try your patterns on [regex101.com](https://regex101.com) before putting them in code. It highlights what matches.

## try / except: surviving bad input

```py
try:
    value = float("1,24,560")
except ValueError:
    print("float() can't read commas. Clean the string first.")
```

Real PDFs always contain something unexpected. A `try / except` lets your program note the problem and carry on instead of crashing on page 187.
