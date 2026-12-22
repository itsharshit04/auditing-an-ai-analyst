# Diagnosing a wrong answer, and common errors

## Diagnosing a wrong answer

For every wrong answer, ask two questions in order. This table tells you where the bug is.

| Gold page retrieved? | Answer correct? | Diagnosis |
| --- | --- | --- |
| ✅ Yes | ✅ Yes | Working. |
| ✅ Yes | ❌ No | **Generation failure.** The right page was there, but the model picked the wrong line, mixed up the year or scope, misread a table, or did the arithmetic wrong. |
| ❌ No | ✅ Yes | **Lucky.** The number appears on another page, or the model guessed. Check the citation. |
| ❌ No | ❌ No | **Retrieval failure.** The right page never reached the model. Look at chunk size, k, the query wording and the table text. |

### Where to look, in order

1. Print `retrieved_pages` for the question. Is the gold page there? At what rank?
2. If yes, read the chunk text. Is the number **inside the chunk**, or did the chunk cut off before the table row?
3. If the number is in the chunk, read the model's answer next to it. Which trap (1 to 8 from Week 1, see [../../week1/notes/03_traps.md](../../week1/notes/03_traps.md)) fits?
4. Write one line in your failure log:

| id | Retrieved? | Correct? | Failure type | Trap # | What happened |
| --- | --- | --- | --- | --- | --- |
| Q007 | No | No | Retrieval | 4 | Table row split across two chunks |

> 🧠 This log is the raw material for your midterm analysis and for the Week 3 failure map.

---

## Common errors and how to fix them

| Error / Symptom | Likely cause | Fix |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'faiss'` | Not installed | `pip install faiss-cpu` |
| `AssertionError` or dtype error in FAISS | Embeddings are not `float32` | Add `dtype="float32"` when making the array |
| `CUDA out of memory` | Model too big for the GPU | Use a smaller model (e.g. the 1.5B one) or restart the runtime |
| Answer is "Not found" for everything | Retrieval returned the wrong chunks | Print `hits` and look at what was retrieved |
| Very slow answers | Running on CPU | Use a free Colab/Kaggle GPU |
| `index.ntotal` ≠ `len(chunks)` | Chunks changed after embedding | Re-run the embedding and index steps in order |
| Weird characters instead of ₹ | File opened without UTF-8 | Use `encoding="utf-8"` |
| Page number is off by one | 0-based vs 1-based | Remember page = position + 1 |

---

Next: [11_mini_tasks.md](11_mini_tasks.md)
