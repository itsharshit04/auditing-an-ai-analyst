# Week 2: Embeddings, Vector Search and Your First RAG

In Week 2 we learn how a computer understands "meaning", turn our parsed pages into a searchable index, connect an open-source LLM and build our first working AI analyst.

> 🚩 **This week ends with your Midterm Submission: the measured accuracy of the analyst you build.** The scorecard requirements and the grading rubric are in [12_midterm.md](12_midterm.md). Read them first, so you know what you are building towards.

---

## 1 · Recap and what we are building this week

Last week you did the groundwork:

- Learned to read financial statements and the eight traps that fool LLMs
- Parsed a real annual report into `report_pages.json` (every page saved with its page number)
- Wrote a gold-standard question set of 20 questions in `questions.csv`
- Finished Assignment 1 and saved your helper functions (like `parse_indian_number`) so you can reuse them

This week we build the AI analyst itself. By the end you will type a question like *"What was the consolidated revenue in FY25?"* and get back an answer with a page citation.

> **💡 What we build this week: a baseline RAG pipeline. It will work for some questions and fail badly for others. That is the goal.** Week 3 is about measuring exactly how and why it fails, and you cannot improve what you have not measured.

Here is the pipeline we are building:

```txt
report_pages.json
      ↓
1. Chunk the pages into small pieces
      ↓
2. Embed each chunk (turn text into numbers)
      ↓
3. Store the numbers in a FAISS index
      ↓
Question → 4. Embed the question → 5. Find the closest chunks → 6. Put them in a prompt → 7. LLM writes the answer
```

### Where we build the analyst

We start building the analyst in step 1 (chunking) and finish it in step 5 (adding the LLM). Each step adds one ability:

| Note | Step | What it adds to your analyst |
| --- | --- | --- |
| [03_chunking.md](03_chunking.md) | Step 1: Chunking | Cuts the report into small pieces, each remembering its page |
| [04_embeddings.md](04_embeddings.md) | Step 2: Embeddings | Gives each piece a "meaning" as numbers |
| [05_faiss_index.md](05_faiss_index.md) | Step 3: FAISS index | A searchable memory of the whole report |
| [06_retrieval.md](06_retrieval.md) | Step 4: Retrieval | Can find the pages that match a question |
| [07_adding_the_llm.md](07_adding_the_llm.md) | Step 5: Adding the LLM | Can write the answer and cite a page. **Your analyst is complete here.** |
| [08_run_and_measure.md](08_run_and_measure.md) | Steps 6 and 7 | Run it on all your questions, then measure it |

> 💡 **The embedding model and the LLM are ready-made open-source models that you download. You do not train them.** What you build is the pipeline that connects them to the report: the chunking, the index, the search and the prompt.

---

## 2 · How RAG works (the open-book exam)

You cannot just give an AI model all 300 pages, because of two limits:

- **Models can only read a limited amount of text at once.** This limit is the **context window**. The small free models we use manage a few thousand words, and a report has over 100,000.
- **Even if it fit, it is wasteful and less accurate.** The model would be searching a haystack.

So we first **find the few relevant passages**, then give only those to the model. This approach is called **RAG (Retrieval-Augmented Generation)**.

RAG works in three steps:

1. **Retrieve**: find the passages of the report most relevant to the question.
2. **Augment**: paste those passages into the prompt.
3. **Generate**: ask the LLM to answer using *only* those passages.

> 🧠 **Think of it as an open-book exam.** The LLM is the student. The report is the textbook. Your search system is the index at the back of the book. If the index points to the wrong page, even a brilliant student will write a wrong answer.

**The key insight of this project:** most wrong answers are *retrieval* failures (the right page never reached the LLM), not *generation* failures. In Week 3 you will test this claim with your own data.

---

Next: [01_key_terms.md](01_key_terms.md)
