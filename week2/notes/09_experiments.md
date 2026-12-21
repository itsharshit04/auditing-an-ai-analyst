# Experiments: change one thing at a time

An experiment is only useful if **one** thing changes and everything else stays fixed. Keep a table like the one below in a notebook cell and fill it in as you go. Run the first one for the midterm, and as many others as you have time for.

| # | Change | Keep fixed | Compare using |
| --- | --- | --- | --- |
| E1 | Chunk size: 100 / 200 / 400 words | overlap, k, model, prompt | Hit@5, MRR |
| E2 | Overlap: 0 / 40 / 80 words | chunk size 200 | Hit@5 |
| E3 | k: 3 / 5 / 10 | chunking | Hit@k and numeric accuracy (more context is not always better for a small model) |
| E4 | Embedding model: `bge-small` vs `all-MiniLM-L6-v2` vs `bge-base` | chunking | Hit@5 and the time taken to embed |
| E5 | Query prefix (see below) | everything else | Hit@5 |
| E6 | Prompt variant A / B / C (see below) | retrieval | numeric accuracy, citation present |

For E1 to E3 you change the numbers in [`src/config.py`](../../src/config.py) (or pass `--size` and `--overlap` to `src/chunking.py`), then re-run `chunking.py` and `embed_index.py` **in that order**. Retrieval-only experiments do not need the LLM, which makes them quick.

## E5: the BGE query instruction

The BGE models were trained so that **queries** (not chunks) start with a short instruction. Try it:

```py
prefix = "Represent this sentence for searching relevant passages: "
q = embed_model.encode([prefix + query], normalize_embeddings=True)
```

## E6: three prompt variants

Keep variant A from the main code. Then try these two system messages and compare.

| Variant | Change to the system message | Idea being tested |
| --- | --- | --- |
| **A** | The baseline from [07_adding_the_llm.md](07_adding_the_llm.md) | Control |
| **B** | Add: "If the context shows several years, use the column for the fiscal year named in the question. State whether the figure is standalone or consolidated." | Targets Traps 2, 3 and 4 directly |
| **C** | Add: "First quote the exact line from the context that contains the answer, then give the final answer." | Quote-then-answer makes the model look before it speaks |

## A tiny log template

| Experiment | Setting | Hit@5 | MRR | Numeric accuracy | Notes |
| --- | --- | --- | --- | --- | --- |
| E1 | 100 words | | | | |
| E1 | 200 words | | | | |
| E1 | 400 words | | | | |

---

## Preview: keyword search with BM25 (optional)

Embeddings match **meaning**. But for exact things like "FY25", "Note 12" or a specific line item, plain keyword matching is often better. **BM25** is the classic keyword scoring method. In Week 3 you will combine the two (hybrid search). Here is a taste.

```bash
pip install rank-bm25
```

```py
from rank_bm25 import BM25Okapi
import numpy as np

tokenized = [c["text"].lower().split() for c in chunks]
bm25 = BM25Okapi(tokenized)

def keyword_retrieve(query, k=5):
    scores = bm25.get_scores(query.lower().split())
    top = np.argsort(scores)[::-1][:k]          # positions of the k highest scores
    return [{**chunks[i], "score": float(scores[i])} for i in top]

for h in keyword_retrieve("consolidated revenue from operations FY25"):
    print("Page", h["page"], round(h["score"], 2))
```

The same snippet is in [../code/03_bm25_preview.py](../code/03_bm25_preview.py).

🧪 **Mini experiment:** compute Hit@5 for `keyword_retrieve` and for the embedding `retrieve` on your question set. Which wins on numeric lookups? Which wins on text questions? Write down one sentence about what you notice. It is the motivation for Week 3.

---

Next: [10_diagnosing_and_errors.md](10_diagnosing_and_errors.md)
