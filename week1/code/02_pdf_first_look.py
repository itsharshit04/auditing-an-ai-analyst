"""Week 1, Section 6, Step 3: open a real annual report and look at its first page.

Run:  python week1/code/02_pdf_first_look.py reports/company_annual_report.pdf
"""
import sys

import pdfplumber

pdf_path = sys.argv[1] if len(sys.argv) > 1 else "reports/company_annual_report.pdf"

with pdfplumber.open(pdf_path) as pdf:
    print("Total pages:", len(pdf.pages))
    page = pdf.pages[0]               # position 0 is the first page
    text = page.extract_text()
    print(text[:500])                 # only the first 500 characters
