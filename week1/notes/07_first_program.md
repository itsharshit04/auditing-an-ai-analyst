# 6. Your First Program: Reading a Real Annual Report

This is the moment things get real. You will take a real annual report PDF and pull the text out of it with Python. The runnable files are in [`../code/`](../code/).

## Step 1: Install the libraries

Run this once in your terminal:

```bash
pip install pdfplumber pymupdf pandas
```

> If `pip` doesn't work, try `pip3`.

- `pdfplumber` is a popular open-source library to extract **text and tables** from PDFs, along with page numbers. Docs: https://github.com/jsvine/pdfplumber
- `pymupdf` (imported as `fitz`) is a very fast PDF reader, which we use if pdfplumber is too slow on 300-page reports.

## Step 2: Download a report

Pick **one NIFTY 50 company**. Search for *"[company name] investor relations annual report"*, open the company's Investor Relations page and download the latest Annual Report PDF. The links for a few companies are in [`../../reports/README.md`](../../reports/README.md).

Make a folder called `reports` and save the PDF there as `company_annual_report.pdf`.

> Pick a company you know and like. It's much more fun to check the numbers of a company whose products you use.

## Step 3: Write and run the code

Copy this into a file called `parse_report.py` and run it (the same code is in [`../code/02_pdf_first_look.py`](../code/02_pdf_first_look.py)):

```py
import pdfplumber

pdf_path = "reports/company_annual_report.pdf"

with pdfplumber.open(pdf_path) as pdf:
    print("Total pages:", len(pdf.pages))
    page = pdf.pages[0]
    text = page.extract_text()
    print(text[:500])
```

### What does each line do?

| Line | Code | What it does |
| --- | --- | --- |
| L1 | `import pdfplumber` | Loads the PDF-reading library. |
| L3 | `pdf_path = "reports/..."` | Stores the file's location in a variable. |
| L5 | `with pdfplumber.open(pdf_path) as pdf:` | Opens the PDF. The `with` block closes the file automatically when we're done. |
| L6 | `len(pdf.pages)` | Counts the pages. |
| L7 | `pdf.pages[0]` | Gets the first page (position 0). |
| L8 | `page.extract_text()` | Pulls out all the text on that page as one string. |
| L9 | `print(text[:500])` | Shows only the first 500 characters, so your screen doesn't flood. |

Example output (yours will look different):

```txt
Total pages: 312
Annual Report 2024-25
Integrated Report
Building a resilient future
Notice of the Annual General Meeting ...
```

## Step 4: Look at a financial table

Find a page in your PDF that has the Statement of Profit and Loss. Note its page number (say 142), and then try (the same code is in [`../code/03_pdf_table_look.py`](../code/03_pdf_table_look.py)):

```py
with pdfplumber.open(pdf_path) as pdf:
    page = pdf.pages[141]          # page 142 → position 141
    print(page.extract_text())
    print("-----------")
    for table in page.extract_tables():
        for row in table:
            print(row)
```

You'll probably see something like:

```txt
Revenue from operations   2,40,000   2,18,000
Other income                 1,500       1,200
Total income              2,41,500   2,19,200
```

Look closely. Can you tell which column is FY25 and which is FY24? A human can (from the header). Your program only sees a flat string. **This is exactly why RAG on financial reports is hard.**

## Step 5: Save every page, with its page number

This is the most important habit of the project: **never lose the page number**. Your answers will cite it, and Week 3's evaluation will check it. The same code is in [`../code/04_save_pages.py`](../code/04_save_pages.py).

```py
import pdfplumber
import json

pdf_path = "reports/company_annual_report.pdf"
pages = []

with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""
        pages.append({"page": i + 1, "text": text})

with open("report_pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False)

print("Saved", len(pages), "pages")
```

| Line | What it does |
| --- | --- |
| `for i, page in enumerate(pdf.pages):` | Goes through every page, with `i` = position (starting at 0). |
| `extract_text() or ""` | Some pages (like scanned images) have no text and return `None`. `or ""` replaces `None` with an empty string so nothing crashes. |
| `"page": i + 1` | Converts Python's 0-based position into the real page number. |
| `json.dump(...)` | Saves the list to a file so we never have to re-parse the PDF. |
| `ensure_ascii=False` | Keeps the ₹ symbol and other special characters intact. |

> A 300-page report can take 1 to 3 minutes to parse. That's normal. This is why we save the result.
