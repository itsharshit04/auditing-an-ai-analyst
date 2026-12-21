# Step 3: The FAISS vector index

If you have 1,648 chunks, you could compare your question against every chunk one by one. But with 100 reports that is over 150,000 chunks. **FAISS** (Facebook AI Similarity Search) is a library from Meta built for exactly this: finding the closest vectors fast. Source: [github.com/facebookresearch/faiss](https://github.com/facebookresearch/faiss)

```py
import faiss

dim = embeddings.shape[1]            # 384
index = faiss.IndexFlatIP(dim)       # IP = inner product (dot product)
index.add(embeddings)

print("Vectors in index:", index.ntotal)
```

| Code | What it does |
| --- | --- |
| `embeddings.shape[1]` | Reads the vector length (384) from the array. |
| `faiss.IndexFlatIP(dim)` | Creates an empty index that compares by dot product. "Flat" means it checks every vector, which is simple and exact. |
| `index.add(embeddings)` | Loads all the chunk vectors into the index. |
| `index.ntotal` | The number of vectors stored. This should equal your chunk count. |

> 🔍 Example output

```txt
Vectors in index: 1648
```

> ✅ **Sanity check:** `index.ntotal` must equal `len(chunks)`. The *position* of a vector in the index is the same as the position of its chunk in the `chunks` list. That link is how we get from "vector #812" back to "page 142".

## Save your index so you never rebuild it

```py
import faiss, json, numpy as np

faiss.write_index(index, "index.faiss")
np.save("embeddings.npy", embeddings)
with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False)

# in your next session, load instead of rebuilding
index = faiss.read_index("index.faiss")
with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)
```

> ⚠️ **On Colab, files disappear when the runtime resets.** Mount Google Drive and save there instead.

```py
from google.colab import drive
drive.mount("/content/drive")
# then save to paths like "/content/drive/MyDrive/wids/index.faiss"
```

## The same code as a script

[`src/embed_index.py`](../../src/embed_index.py) embeds every chunk, builds the index, checks `ntotal == len(chunks)` and saves `embeddings.npy` and `index.faiss`:

```bash
python src/embed_index.py
```

---

Next: [06_retrieval.md](06_retrieval.md)
