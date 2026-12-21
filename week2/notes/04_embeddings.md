# Step 2: Embeddings (turning meaning into numbers)

## The idea

How can a computer know that "turnover" and "revenue" mean the same thing? An **embedding model** is a neural network trained to place similar meanings close together as lists of numbers.

Imagine a map where each piece of text gets coordinates. Texts about money are in one area, texts about cricket in another. Here is a tiny toy example with just 2 numbers per word:

| Text | Vector (toy) |
| --- | --- |
| revenue | [0.9, 0.1] |
| turnover | [0.8, 0.2] |
| cricket | [0.1, 0.9] |

To measure closeness we use the **dot product** (multiply matching numbers and add):

- revenue · turnover = 0.9×0.8 + 0.1×0.2 = **0.74** → close
- revenue · cricket = 0.9×0.1 + 0.1×0.9 = **0.18** → far

Real embedding models do exactly this, just with **384 numbers** instead of 2. The text with the highest score is the best match.

Try the toy example yourself: [../code/02_toy_embeddings.py](../code/02_toy_embeddings.py).

> 💡 This is why RAG can find "turnover" when you search "revenue". It matches by **meaning**, not by exact words. It is also why it sometimes confuses "FY24 revenue" with "FY25 revenue": their meanings are very close!

## Install

```bash
pip install sentence-transformers faiss-cpu numpy
```

`sentence-transformers` is a popular open-source library with free embedding models that run on a normal laptop. Docs: [sbert.net](https://www.sbert.net)

## The code

```py
from sentence_transformers import SentenceTransformer
import numpy as np

embed_model = SentenceTransformer("BAAI/bge-small-en-v1.5")

texts = [c["text"] for c in chunks]

embeddings = embed_model.encode(
    texts,
    normalize_embeddings=True,
    show_progress_bar=True,
)
embeddings = np.array(embeddings, dtype="float32")

print(embeddings.shape)
```

| Code | What it does |
| --- | --- |
| `SentenceTransformer("BAAI/bge-small-en-v1.5")` | Downloads and loads a small free embedding model (first run takes a minute). |
| `texts = [c["text"] for c in chunks]` | Pulls the raw text out of each chunk. |
| `.encode(texts, ...)` | Converts every chunk into a 384-number vector. |
| `normalize_embeddings=True` | Scales each vector to length 1, so the dot product equals cosine similarity. |
| `show_progress_bar=True` | Shows progress, since 1,000+ chunks take a while. |
| `dtype="float32"` | FAISS needs this exact number type. |

> 🔍 Example output

```txt
(1648, 384)
```

That means 1,648 chunks, each as 384 numbers.

> ⏱️ On a laptop CPU this can take 2 to 5 minutes for a full report. On a free Colab GPU, under a minute. Save your embeddings so you do not redo it: `np.save("embeddings.npy", embeddings)`.

---

Next: [05_faiss_index.md](05_faiss_index.md)
