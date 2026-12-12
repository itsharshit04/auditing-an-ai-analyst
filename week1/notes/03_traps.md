# 4. The Traps That Fool LLMs

The most important section of the week. Every trap below is a place where an LLM can sound confident and be completely wrong. In Week 3 you will measure how often your system falls into each one.

## Trap 1: Units (₹ crore, ₹ lakh, ₹ million)

Indian reports use the Indian numbering system. Always check the table header, which says something like "₹ in crore" or "₹ in lakh".

| Unit | In numbers |
| --- | --- |
| 1 lakh | 1,00,000 (one hundred thousand) |
| 1 crore | 1,00,00,000 (ten million) |
| 1 crore | 100 lakh |
| 1 lakh crore | 1,00,000 × 1,00,00,000 = 10¹² (one trillion) |

## Trap 2: Fiscal years

Almost all Indian companies run April to March.

- **FY25** (or FY2024-25) = 1 April 2024 to 31 March 2025
- Reports label columns in different ways: "2024-25", "March 31, 2025", "Current year".
- A question like "What was Infosys's revenue in 2024?" is **ambiguous**. FY24 or calendar year 2024? A good question always says the FY.

## Trap 3: Standalone vs Consolidated

Most large companies publish both. The numbers are different. An LLM will happily quote one when you asked for the other.

## Trap 4: Tables

When you extract text from a PDF, a neat table can turn into a messy line like `Revenue 2,40,000 2,18,000`. Which number is which year? The model has to guess.

## Trap 5: Restated numbers

Sometimes last year's figures are corrected (restated) in the next report. So "FY24 revenue" can show a different number in the FY24 report and in the FY25 report.

## Trap 6: Printed page number vs PDF page number

The number printed at the bottom of a page is often **not** the position of that page in the PDF. Covers, contents pages and roman-numeral pages shift everything. Page "142" on paper might be PDF page 150.

- Your code only sees the PDF position (`pdf.pages[i]`, so page = i + 1).
- Decide once: **in this project we always cite the PDF position**, and the question set says "PDF page".

## Trap 7: Brackets, dashes and signs

- Negative numbers are usually written in brackets: `(1,200)` means minus 1,200.
- A dash such as `-` or `—` means nil, not minus.
- Headers like "(₹ in crore, except per-share data)" mean the EPS row is in plain rupees, not crore.
- Percentage columns sit next to value columns and look like numbers too.

## Trap 8: Look-alike metrics

| If you ask for | The model might return |
| --- | --- |
| Revenue from operations | Total income (which includes other income) |
| Profit after tax (PAT) | Profit before tax, or Total comprehensive income |
| Net profit of the group | Profit attributable to owners of the parent (excludes the minority share) |
| Borrowings | Total liabilities, or only the non-current part |
| Dividend per share | The total dividend amount |

**Your job in Week 3:** tag every wrong answer with the number of the trap that caused it. By the end you will have a failure map of your own system.
