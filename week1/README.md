# Week 1: Foundations

Finance basics, the eight traps that fool LLMs, Python and pandas, your first PDF parser, a 20-question gold set and Assignment 1.

**This week you build no AI yet.** You get comfortable with the material and write the answer key that will grade your analyst later.

## Follow this order

| # | Do this | File |
| --- | --- | --- |
| 1 | Read the project intro, the roadmap and the setup checklist | [notes/00_project_intro.md](notes/00_project_intro.md) |
| 2 | Learn the finance words and formulas | [notes/01_finance_terms.md](notes/01_finance_terms.md) |
| 3 | See how an annual report is laid out, do the scavenger hunt | [notes/02_report_anatomy.md](notes/02_report_anatomy.md) |
| 4 | Read the eight traps. This is the most important page of the week. | [notes/03_traps.md](notes/03_traps.md) |
| 5 | Run the Python basics and read the output | [code/01_python_basics.py](code/01_python_basics.py) |
| 6 | Download a report into `reports/` (links in [reports/README.md](../reports/README.md)) and look at page 1 | [code/02_pdf_first_look.py](code/02_pdf_first_look.py) |
| 7 | Look at a financial table on one page | [code/03_pdf_table_look.py](code/03_pdf_table_look.py) |
| 8 | Save every page with its PDF page number | [code/04_save_pages.py](code/04_save_pages.py) |
| 9 | Practise pandas and the question-set quality checks | [code/05_pandas_basics.py](code/05_pandas_basics.py) |
| 10 | Write your 20 gold questions | [notes/04_gold_question_set.md](notes/04_gold_question_set.md) and [../data/questions_template.csv](../data/questions_template.csv) |
| 11 | Do Assignment 1 (Part A, Part B, optional Part C) | [assignment1_report_detective/](assignment1_report_detective/) |
| 12 | Finish the mini tasks | [notes/05_mini_tasks.md](notes/05_mini_tasks.md) |

## How to run the code

```bash
pip install pdfplumber pandas numpy

python week1/code/01_python_basics.py
python week1/code/02_pdf_first_look.py reports/company_annual_report.pdf
python week1/code/03_pdf_table_look.py reports/company_annual_report.pdf 142
python week1/code/04_save_pages.py reports/company_annual_report.pdf
python week1/code/05_pandas_basics.py                # on data/sample_questions.csv
python week1/code/05_pandas_basics.py questions.csv  # on your own question set
```

Run the commands from the root of the repo. `report_pages.json` appears in the folder you run `04_save_pages.py` from, and git ignores it.

`src/parse_report.py` does the same job as `04_save_pages.py` with extra options such as `--max-pages 20` for a quick test.

## What to keep for the midterm

`report_pages.json` (or the script that makes it), `questions.csv` with at least 20 questions, and your Assignment 1 notebook showing 19/19.
