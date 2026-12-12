"""Week 1, Section 5: the 10 small Python ideas, as one runnable file.

Run:  python week1/code/01_python_basics.py
Read the printed output next to the code. Change a value and run it again.
"""
import re

print("--- 1. Variables ---")
company = "Infosys"
revenue_fy24 = 153670      # ₹ crore (illustrative number)
revenue_fy25 = 162990      # ₹ crore (illustrative number)
growth = (revenue_fy25 - revenue_fy24) / revenue_fy24 * 100
print(growth)              # 6.07...
print(round(growth, 2))    # 6.07

print("\n--- 2. Lists ---")
revenues = [121641, 146767, 153670, 162990, 175000]   # illustrative
print(revenues[0])         # first year
print(revenues[-1])        # last year
print(len(revenues))       # 5
revenues.append(190000)    # add a value at the end
print(revenues)

print("\n--- 3. Dictionaries ---")
question = {
    "id": "Q001",
    "question": "What was the consolidated revenue from operations in FY25?",
    "company": "Infosys",
    "fiscal_year": "FY25",
    "gold_answer": 162990,
    "unit": "₹ crore",
    "page": 142,
}
print(question["company"])
print(question["page"])
question["page"] = 143     # change a value
print(question["page"])

pages = [
    {"page": 1, "text": "Annual Report 2024-25 ..."},
    {"page": 2, "text": "Contents ..."},
]
print(pages[1]["text"])    # a list of dictionaries is how we hold pages and questions

print("\n--- 4. Loops ---")
for year, rev in zip(["FY23", "FY24", "FY25"], [146767, 153670, 162990]):
    print(year, "→", rev)

for i, page in enumerate(pages):
    print(i, page["page"])  # position starts at 0, but page numbers start at 1!

print("\n--- 5. Functions ---")
def yoy_growth(this_year, last_year):
    return (this_year - last_year) / last_year * 100

print(yoy_growth(162990, 153670))   # 6.06...

print("\n--- 6. Importing libraries ---")
# These need pip install pdfplumber pandas. We import them for real in the next files.
#   import pdfplumber      reads PDFs, text and tables
#   import json            saves and loads data files
#   import pandas as pd    organises data in tables
#   from pathlib import Path   works with files and folders
print("(see the comments above)")

print("\n--- 7. Strings ---")
s = "  Revenue from operations   2,40,000  "
print(s.strip())                      # removes spaces at both ends
print(s.split())                      # ['Revenue', 'from', 'operations', '2,40,000']
print("2,40,000".replace(",", ""))    # 240000 (still a string)
print("revenue" in s.lower())         # True: lower() makes matching case-insensitive

print("\n--- 8. f-strings ---")
company, fy, rev = "Infosys", "FY25", 162990
print(f"{company} {fy}: ₹{rev:,} crore")   # note: Western grouping 162,990, not Indian 1,62,990

print("\n--- 9. Regular expressions ---")
line = "Revenue from operations 2,40,000 2,18,000"
print(re.findall(r"[\d,]+", line))    # ['2,40,000', '2,18,000'] (still strings)

print("\n--- 10. try / except ---")
try:
    value = float("1,24,560")
except ValueError:
    print("float() can't read commas. Clean the string first.")
