"""Step 1 (Week 1): turn an annual report PDF into report_pages.json.

Every page is saved with its PDF page number (position + 1). We always cite the PDF
position, never the number printed at the bottom of the page.

Usage:
    python src/parse_report.py reports/company_annual_report.pdf
    python src/parse_report.py reports/company_annual_report.pdf --max-pages 20   # quick test
"""
import argparse
import json

import pdfplumber

from config import PAGES_JSON


def parse_pdf(pdf_path, out_path=PAGES_JSON, max_pages=None):
    pages = []
    with pdfplumber.open(pdf_path) as pdf:
        total = len(pdf.pages)
        for i, page in enumerate(pdf.pages):
            if max_pages is not None and i >= max_pages:
                break
            text = page.extract_text() or ""      # scanned pages return None
            pages.append({"page": i + 1, "text": text})   # 0-based position -> 1-based page
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(pages, f, ensure_ascii=False)
    empty = sum(1 for p in pages if not p["text"].strip())
    print(f"Saved {len(pages)} of {total} pages to {out_path} ({empty} pages without text)")
    return pages


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf_path")
    parser.add_argument("--out", default=str(PAGES_JSON))
    parser.add_argument("--max-pages", type=int, default=None)
    args = parser.parse_args()
    parse_pdf(args.pdf_path, args.out, args.max_pages)
