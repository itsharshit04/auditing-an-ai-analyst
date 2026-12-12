"""Week 1, Section 6, Step 4: look at a financial table on one page.

Find the PDF page of the Statement of Profit and Loss first (say 142), then:
    python week1/code/03_pdf_table_look.py reports/company_annual_report.pdf 142

Can you tell which column is the current year and which is last year from the flat text?
A human can (from the header). Your program only sees a flat string.
"""
import sys

import pdfplumber

pdf_path = sys.argv[1] if len(sys.argv) > 1 else "reports/company_annual_report.pdf"
page_no = int(sys.argv[2]) if len(sys.argv) > 2 else 142

with pdfplumber.open(pdf_path) as pdf:
    page = pdf.pages[page_no - 1]     # page 142 -> position 141
    print(page.extract_text())
    print("-----------")
    for table in page.extract_tables():
        for row in table:
            print(row)
