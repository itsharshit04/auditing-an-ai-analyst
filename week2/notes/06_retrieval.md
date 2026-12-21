# Step 4: Searching (retrieval)

To search: embed the question the same way, then ask FAISS for the top-k closest chunks.

```py
def retrieve(query, k=5):
    q = embed_model.encode([query], normalize_embeddings=True)
    q = np.array(q, dtype="float32")
    scores, ids = index.search(q, k)

    results = []
    for score, i in zip(scores[0], ids[0]):
        results.append({**chunks[i], "score": float(score)})
    return results

hits = retrieve("What was the consolidated revenue from operations in FY25?")
for h in hits:
    print(f"Page {h['page']}  score={h['score']:.3f}")
    print(h["text"][:200])
    print()
```

| Code | What it does |
| --- | --- |
| `encode([query], ...)` | Embeds the question into a 384-number vector (note the list brackets: the model expects a list). |
| `index.search(q, k)` | Returns the scores and the positions (ids) of the k closest chunks. |
| `zip(scores[0], ids[0])` | Pairs each score with its chunk position. |
| `{**chunks[i], "score": ...}` | Copies the chunk (text and page) and adds the score. |

> 🔍 Example output (illustrative)

```txt
Page 142  score=0.812
Statement of Profit and Loss for the year ended March 31, 2025 Revenue from operations ...

Page 38  score=0.774
Management Discussion and Analysis: our revenue from operations grew ...
```

## 🧪 Your first experiment

Pick a question from your gold set. In `questions.csv` you already wrote down the **gold page**, the page where you found its answer. Is that gold page among the pages of the top 5 results? Check it like this:

```py
gold_page = 142                                   # the page column for this question
hits = retrieve("What was the consolidated revenue from operations in FY25?", k=5)
print([h["page"] for h in hits])                  # e.g. [142, 38, 7, 142, 211]
print(gold_page in [h["page"] for h in hits])     # True means retrieval found it
```

If it prints `False`, the LLM would never see the answer. Try:

- a different `size` (100, 200, 400) in the chunking step,
- rephrasing the question,
- a bigger `k`.

You have just done your first RAG experiment. Retrieval quality is the heart of this project.

## The same code as a script

[`src/retrieve.py`](../../src/retrieve.py) wraps this in a `Retriever` class:

```bash
python src/retrieve.py "What was the consolidated revenue from operations in FY25?"
```

---

Next: [07_adding_the_llm.md](07_adding_the_llm.md)
