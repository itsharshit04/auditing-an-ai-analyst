# Auditing an AI Analyst

**WiDS 6.0 (UGAC, IIT Bombay) · Guided project · 4 weeks**

Build your own "chat with an annual report" system using free open-source models, then **measure how accurate it is, find out why it fails, and improve it**.

We are **not** uploading a PDF to ChatGPT and checking whether it answers correctly. We build the analyst ourselves: PDF parser, chunking, embeddings, a vector index, retrieval and an LLM that answers with a page citation. Then we score it on a question set we write ourselves.

> **Build → Test → Find the failures → Improve**

> **Status:** Weeks 1 and 2 are available. Weeks 3 and 4 are added week by week as the course goes on. If you forked this repo earlier, click **Sync fork** on your fork's GitHub page to get the new week.

## The 4-week plan

| Week | Theme | You build | Milestone |
| --- | --- | --- | --- |
| 1 | Foundations | Finance basics, Python and pandas, a PDF parser, a 20-question gold set | Assignment 1 (auto-graded, 19 tests) |
| 2 | Baseline RAG | Chunking, embeddings, FAISS index, LLM answers, `baseline_results.csv` | **Midterm: your measured accuracy scorecard** |
| 3 | Evaluation | Stricter evaluation, failure map, hybrid search, re-ranking | Weekly mini tasks |
| 4 | Improve and report | Calculator tool for ratios, before/after comparison, final report | **Final submission** |

## How the pipeline fits together

```txt
Annual report PDF
   ↓  src/parse_report.py     (Week 1)  → report_pages.json  (every page with its PDF page number)
   ↓  src/chunking.py         (Week 2)  → chunks.json
   ↓  src/embed_index.py      (Week 2)  → embeddings.npy + index.faiss
Question
   ↓  src/retrieve.py         top-k closest chunks
   ↓  src/answer.py           LLM writes an answer + "Source: p. N"
   ↓  src/run_baseline.py     all questions → results/baseline_results.csv
   ↓  src/evaluate.py         Hit@k, MRR, numeric accuracy, citation accuracy
```

The embedding model (`BAAI/bge-small-en-v1.5`) and the LLM (`Qwen/Qwen2.5-1.5B-Instruct`) are ready-made open-source models that are downloaded. You do not train them. What you build is the pipeline around them.

## Start here

| Week | Open this | Status |
| --- | --- | --- |
| 1 | [week1/README.md](week1/README.md) | Available |
| 2 | [week2/README.md](week2/README.md) | Available. Ends with the midterm. |
| 3 | `week3/` | Coming |
| 4 | `week4/` | Coming |

Each week's README lists every step in order, with the file to open for each.

## Repository layout

```txt
auditing-an-ai-analyst/
├── README.md
├── requirements.txt
├── reports/                      put your annual report PDFs here (not committed)
├── data/
│   ├── questions_template.csv    columns for your gold-standard question set
│   └── sample_questions.csv      five illustrative rows
├── src/
│   ├── config.py                 paths and model names in one place
│   ├── parse_report.py           PDF -> report_pages.json
│   ├── chunking.py               pages -> chunks.json                 (Week 2)
│   ├── embed_index.py            chunks -> embeddings + FAISS index   (Week 2)
│   ├── retrieve.py               question -> top-k chunks             (Week 2)
│   ├── answer.py                 question -> LLM answer with citation (Week 2)
│   ├── run_baseline.py           run every gold question, save results (Week 2)
│   └── evaluate.py               the accuracy scorecard                (Week 2)
├── week1/
│   ├── README.md                 start here: the Week 1 steps in order
│   ├── notes/                    the Week 1 teaching notes (finance terms, traps, gold set...)
│   ├── code/                     numbered runnable files, 01 to 05
│   └── assignment1_report_detective/   Parts A, B, C, starter code and the 19-test checker
├── week2/
│   ├── README.md                 start here: the Week 2 steps in order and the midterm
│   ├── notes/                    teaching notes 00 to 13 (RAG, chunking, embeddings, FAISS, LLM, scoring, midterm)
│   └── code/                     small runnable files: NumPy, toy embeddings, BM25 preview
├── week3/   week4/                      added week by week
└── results/                      baseline_results.csv and scorecards go here
```

## Setup

```bash
python --version                 # 3.10 or newer
pip install -r requirements.txt
```

A free Google Colab or Kaggle GPU is recommended from Week 2. On a CPU-only laptop the LLM works but takes about a minute per answer.

## Quick start

```bash
# 1. put a report in reports/, e.g. reports/company_annual_report.pdf
python src/parse_report.py reports/company_annual_report.pdf          # -> report_pages.json

# 2. write at least 20 gold questions in questions.csv (see data/questions_template.csv)

# 3. build the search index
python src/chunking.py                                                # -> chunks.json
python src/embed_index.py                                             # -> embeddings.npy, index.faiss

# 4. ask a question
python src/answer.py "What was the consolidated revenue from operations in FY25?"

# 5. run all questions, then score them
python src/run_baseline.py                                            # -> results/baseline_results.csv
python src/evaluate.py                                                # prints the scorecard
```

## Ground rules

- Cite the **PDF page position**, not the printed page number. Page = position in the PDF, counting from 1.
- Write every gold answer yourself from the PDF. Never take gold answers from a model.
- Compare numbers, never strings (`1,62,990` and `162,990` are the same number).
- Change one thing at a time when you experiment.
- State any AI assistance you used for code in your own README.

## Midterm (end of Week 2)

Your midterm is the **measured accuracy of the analyst you built**: a one-page scorecard with Hit@1, Hit@3, Hit@5, MRR, numeric accuracy and citation accuracy on your full question set (20 or more questions), a breakdown by question type, the chunk-size experiment table and five labelled failure cases. You are graded on how correctly and honestly you measured, not on how high the score is.

## Credits

Course material by the project mentor, WiDS 6.0, UGAC, IIT Bombay.

AI assistance: I used an AI assistant (Muse) for guidance and code help during Week 1. All gold answers in questions.csv were written by me directly from the annual reports.
Week 2: baseline RAG built and measured (see midterm_scorecard.md). AI assistance: I used an AI assistant (Muse) for guidance and code help during Week 2. All gold answers were written by me directly from the annual reports, and all results were produced by running the pipeline myself on Colab.
