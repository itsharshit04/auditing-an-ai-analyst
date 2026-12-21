# Week 2: Baseline RAG and the midterm

Embeddings, a FAISS index, retrieval, an open-source LLM and your first accuracy scorecard.

**This week you build the analyst.** Last week you got the report into `report_pages.json` and wrote the answer key. This week a program reads those pages, finds the right ones for a question and writes an answer with a page citation. Then you measure how good it is. **That measurement is your midterm.**

> **Before you start:** the scorecard and the grading rubric are in [notes/12_midterm.md](notes/12_midterm.md). Read them first.

## Follow this order

| # | Do this | File |
| --- | --- | --- |
| 1 | Read what RAG is, what we are building and where the analyst gets built | [notes/00_overview_and_rag.md](notes/00_overview_and_rag.md) |
| 2 | Learn the new words (chunk, embedding, Hit@k, MRR...) | [notes/01_key_terms.md](notes/01_key_terms.md) |
| 3 | Learn the Python you need: NumPy, list comprehensions, JSON | [notes/02_python_needed.md](notes/02_python_needed.md) and [code/01_numpy_and_lists.py](code/01_numpy_and_lists.py) |
| 4 | **Step 1.** Cut the pages into chunks | [notes/03_chunking.md](notes/03_chunking.md) and `src/chunking.py` |
| 5 | **Step 2.** Turn chunks into numbers (embeddings), try the toy example | [notes/04_embeddings.md](notes/04_embeddings.md) and [code/02_toy_embeddings.py](code/02_toy_embeddings.py) |
| 6 | **Step 3.** Build and save the FAISS index | [notes/05_faiss_index.md](notes/05_faiss_index.md) and `src/embed_index.py` |
| 7 | **Step 4.** Search: find the top-k chunks, check the gold page by hand | [notes/06_retrieval.md](notes/06_retrieval.md) and `src/retrieve.py` |
| 8 | **Step 5.** Add the LLM. **Your analyst is complete here.** | [notes/07_adding_the_llm.md](notes/07_adding_the_llm.md) and `src/answer.py` |
| 9 | **Steps 6 and 7.** Run every question, then measure Hit@k, MRR, numeric and citation accuracy | [notes/08_run_and_measure.md](notes/08_run_and_measure.md), `src/run_baseline.py` and `src/evaluate.py` |
| 10 | Run experiments (E1 to E6) and, optionally, the BM25 preview | [notes/09_experiments.md](notes/09_experiments.md) and [code/03_bm25_preview.py](code/03_bm25_preview.py) |
| 11 | Diagnose wrong answers and fix common errors | [notes/10_diagnosing_and_errors.md](notes/10_diagnosing_and_errors.md) |
| 12 | Finish the mini tasks | [notes/11_mini_tasks.md](notes/11_mini_tasks.md) |
| 13 | **Package and submit your midterm** | [notes/12_midterm.md](notes/12_midterm.md) |
| 14 | Keep these links handy | [notes/13_resources.md](notes/13_resources.md) |

## How to run it

Run everything from the root of the repo. You need `report_pages.json` (Week 1) and `questions.csv` (your 20 or more gold questions) in the repo root.

```bash
pip install -r requirements.txt

python src/chunking.py                  # report_pages.json -> chunks.json
python src/embed_index.py               # chunks.json -> embeddings.npy + index.faiss
python src/retrieve.py "What was the consolidated revenue from operations in FY25?"
python src/answer.py   "What was the consolidated revenue from operations in FY25?"
python src/run_baseline.py              # every question -> results/baseline_results.csv
python src/evaluate.py                  # the scorecard
```

Use a free **Google Colab or Kaggle GPU** for `answer.py` and `run_baseline.py`. On a CPU-only laptop each answer takes about a minute.

## What has been tested

| File | Status |
| --- | --- |
| `src/chunking.py`, `src/evaluate.py` | Tested by the mentor on a real PDF and on a small hand-calculated example |
| `week2/code/01_numpy_and_lists.py`, `02_toy_embeddings.py` | Tested |
| `src/embed_index.py`, `src/retrieve.py`, `src/answer.py`, `src/run_baseline.py` | Written from the Week 2 notes, **not yet run end to end** (they need FAISS and model downloads). If one fails for you, tell your mentor with the error message. |
| `week2/code/03_bm25_preview.py` | Not yet run (needs `rank-bm25`) |

## Midterm submission (end of Week 2)

The **measured accuracy of the analyst you built**: one link to your repo containing `questions.csv` (20 or more questions), your pipeline, `results/baseline_results.csv`, your Assignment 1 notebook (19/19) and a one-page scorecard with Hit@1, Hit@3, Hit@5, MRR, numeric accuracy, citation accuracy, a breakdown by question type, an E1 chunk-size table and five labelled failure cases. Full details and rubric: [notes/12_midterm.md](notes/12_midterm.md).

You are graded on how correctly and honestly you measured, not on how high the score is.
