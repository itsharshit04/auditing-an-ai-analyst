# 1. Introduction to the Project

Every day, analysts at banks, mutual funds and research firms open a 300-page annual report and hunt for one number: *how much did revenue grow? How much debt does this company have? What risks does it warn about?* It takes hours.

So the obvious question: **can an AI do this for us?** Tools like ChatGPT can answer finance questions, but they sound confident even when they are wrong. They mix up financial years, confuse ₹ crore with ₹ lakh, or quote a number that doesn't exist in the report. In finance, one wrong digit can mean a very wrong decision.

By the end of this project, **you** will build an AI analyst *and* test how much you can trust it.

> **What we are building:** a Python program that reads annual reports of NIFTY 50 companies, finds the right passage for a question and answers it with an open-source LLM, citing the page number. Then we score it against a question set that we write ourselves, and study where and why it fails.

This technique is called **RAG (Retrieval-Augmented Generation)**. It powers most "chat with your documents" products today.

> **What this project is, and what it is not.** We are **not** uploading a PDF to ChatGPT and checking whether it answers correctly. We build our own AI analyst with free open-source models, test its accuracy on a question set we write ourselves, find out **why** it gets things wrong, and work on improving that accuracy week by week.
> **Build → Test → Find the failures → Improve.**

## The whole project in one picture

```txt
Annual report PDFs
      ↓
Parse the pages (Week 1)
      ↓
Split into chunks → turn into numbers (embeddings) → store in a search index (Week 2)
      ↓
Question comes in → find the most relevant chunks → give them to an LLM → answer + page number (Week 2)
      ↓
Compare answers with the correct ones → measure accuracy, find failure modes (Week 3)
      ↓
Fix the biggest problems + final report (Week 4)
```

This week we are not building any AI yet. We learn the finance basics, brush up the Python we need, extract text from a real PDF, and write the questions that will grade our system later.

## The 4-week roadmap

| Week | Theme | What you build | Milestone |
| --- | --- | --- | --- |
| 1 | Foundations | Finance basics, Python and pandas, a PDF parser, a question set | Assignment 1 (auto-graded) |
| 2 | Baseline RAG | Chunking, embeddings, FAISS index, LLM answers, `baseline_results.csv` | Midterm submission (end of Week 2) |
| 3 | Evaluation | Retrieval hit rate, numeric accuracy, citation checks, hybrid search, re-ranking | Weekly mini tasks |
| 4 | Improve and report | Calculator tool for ratios, failure analysis, final report | Final submission |

The midterm is the **measured accuracy of the analyst you built**: a one-page scorecard (Hit@k, MRR, numeric accuracy, citation accuracy) backed by your pipeline and results file.

## Setup checklist (30 minutes, do this first)

- [ ] Python 3.10 or newer installed (check with `python --version`)
- [ ] A Google Colab or Kaggle account (needed from Week 2)
- [ ] A Notion page for your work. You will link it in the midterm submission.
- [ ] A project folder with `reports/`, `data/`, `src/` and `notebooks/`
- [ ] At least one NIFTY 50 annual report PDF downloaded
