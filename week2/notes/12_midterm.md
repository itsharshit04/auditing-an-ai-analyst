# 🚩 Midterm Submission (end of Week 2)

This is the first checkpoint of the 4-week project. Your submission is the **measured accuracy of the analyst you built**: a one-page scorecard of numbers, backed by your pipeline and your results file. A low score is completely fine, as long as it is measured correctly and reported honestly.

**Deadline:** `DD Month YYYY, HH:MM IST` (your mentor will confirm the date and where to send the link).

## What to submit

### 1. A repo or Notion page containing

- [ ] `report_pages.json` for at least 2 reports (or the script that regenerates it)
- [ ] `questions.csv` with at least **20** gold questions: all 5 question types, at least 2 companies
- [ ] The pipeline as a notebook or scripts: chunking, embeddings, FAISS index, retrieval, LLM answers
- [ ] `baseline_results.csv`, produced from the **full** question set
- [ ] Your Assignment 1 notebook showing **19/19**
- [ ] A short `README` with: how to run it, the models used, and how long a run takes

### 2. Your accuracy scorecard (one page, as a PDF or a Notion page) that contains

- [ ] The **headline table** below, filled in from your full question set
- [ ] The same numbers **broken down by question type** (numeric, comparison, ratio, text, trap). [08_run_and_measure.md](08_run_and_measure.md) gives the code.
- [ ] The **E1 chunk-size table** with at least 3 chunk sizes
- [ ] **Five failure cases**, each labelled retrieval or generation, with the trap number from Week 1
- [ ] 2 to 3 sentences on what you will try in Week 3

## The headline table

Copy this table into your scorecard and fill in the last column. Report each number to 2 or 3 decimals.

| Metric | What it tells you | Your baseline |
| --- | --- | --- |
| Retrieval Hit@1 | Was the gold page the very first result? | |
| Retrieval Hit@3 | Was it in the top 3? | |
| Retrieval Hit@5 | Was it in the top 5? | |
| MRR | How near the top was the gold page, on average? | |
| Numeric accuracy | How often was the number in the answer correct? | |
| Citation accuracy | How often did the answer cite the right page? | |
| Questions evaluated | Must be your full set (20 or more) | |

`python src/evaluate.py` prints every number in this table, overall and by question type.

## Grading rubric (100 points)

**You are graded on how correctly and honestly you measured, not on how high your score is.** A careful report of 0.40 earns more than an unchecked 0.90.

| Criterion | Points | What full marks look like |
| --- | --- | --- |
| **Data and gold set** | 20 | 20 or more questions, all 5 types, 2 or more companies. Page, scope and unit filled in for every row. Gold answers written by you from the PDF. |
| **Working pipeline** | 20 | Runs end to end from the repo by following the README. Answers cite pages. Generation is deterministic (`do_sample=False`). |
| **Accuracy scorecard** | 30 | Hit@k, MRR, numeric accuracy and citation accuracy computed correctly on the full set, with a breakdown by question type. The E1 table has at least 3 chunk sizes and a conclusion. |
| **Failure analysis** | 15 | Five failures, correctly labelled retrieval or generation, with trap numbers. The observations are specific, not generic. |
| **Code quality and honesty** | 10 | Readable code, Assignment 1 functions reused, a clear README. Any AI assistance for code is stated in the README. |
| **Assignment 1** | 5 | Notebook included, with 19/19 visible. |

## Common ways to lose marks

- Citing the **printed** page number instead of the PDF position (Trap 6).
- Gold answers copied from the model's output. They must come from the PDF.
- Only one company, or evaluating on 5 questions instead of the full set.
- No README, or a pipeline that only runs on your laptop.
- Reporting a single accuracy number with no breakdown of what went wrong.

---

Next: [13_resources.md](13_resources.md)
