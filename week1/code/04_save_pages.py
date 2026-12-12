"""Week 1, Section 6, Step 5: save every page with its page number.

Never lose the page number: answers will cite it and Week 3's evaluation checks it.
This is the minimal version from the Notion page. src/parse_report.py is the same idea
with command-line options.

Run:  python week1/code/04_save_pages.py reports/company_annual_report.pdf
"""
import json
import sys

import pdfplumber

pdf_path = sys.argv[1] if len(sys.argv) > 1 else "reports/company_annual_report.pdf"
pages = []

with pdfplumber.open(pdf_path) as pdf:
    for i, page in enumerate(pdf.pages):
        text = page.extract_text() or ""        # scanned pages return None
        pages.append({"page": i + 1, "text": text})   # 0-based position -> real page number

with open("report_pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, ensure_ascii=False)

print("Saved", len(pages), "pages")
