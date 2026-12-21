# Step 1: Chunking

Embedding models work best on short pieces of text, not whole pages. So we cut each page into **chunks**.

Two choices matter a lot, and you will experiment with both:

- **Chunk size**: how many words per chunk. Too small, and a chunk loses its context (a number without its label). Too large, and the meaning gets diluted and a search cannot pinpoint it.
- **Overlap**: how many words repeat between neighbouring chunks. This prevents a sentence or a table row from being sliced in half.

```txt
Page text:   [ word1 .... word200 .... word400 .... word600 ]
Chunk 1:     [ word1 ......... word200 ]
Chunk 2:                 [ word160 ......... word360 ]     ← 40 words overlap
Chunk 3:                              [ word320 ......... word520 ]
```

## The code

```py
import json

with open("report_pages.json", encoding="utf-8") as f:
    pages = json.load(f)

def chunk_page(text, page_no, size=200, overlap=40):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        piece = " ".join(words[start:start + size])
        chunks.append({"text": piece, "page": page_no})
        start += size - overlap
    return chunks

chunks = []
for p in pages:
    if p["text"].strip():
        chunks.extend(chunk_page(p["text"], p["page"]))

print("Total chunks:", len(chunks))
print(chunks[0])
```

| Code | What it does |
| --- | --- |
| `text.split()` | Breaks the text into a list of words. |
| `words[start:start + size]` | Takes 200 words starting from `start`. |
| `" ".join(...)` | Glues the words back into a string. |
| `{"text": ..., "page": page_no}` | Stores the chunk **with its page number** so we can cite it later. |
| `start += size - overlap` | Moves forward by 160 words (200 − 40), which creates the overlap. |
| `if p["text"].strip()` | Skips empty pages (like blank or image-only pages). |
| `chunks.extend(...)` | Adds all chunks of this page to the big list. |

> 🔍 Example output (yours will differ)

```txt
Total chunks: 1648
{'text': 'Annual Report 2024-25 Integrated Report Building a resilient future ...', 'page': 1}
```

> ⚠️ A chunk never crosses a page boundary in this version. A table that spans two pages will be split. Remember this for Week 3's failure analysis.

## The same code as a script

[`src/chunking.py`](../../src/chunking.py) does this and saves `chunks.json`:

```bash
python src/chunking.py                       # size 200, overlap 40
python src/chunking.py --size 400 --overlap 80
```

It refuses to run if `overlap >= size`, because the window would never move forward.

---

Next: [04_embeddings.md](04_embeddings.md)
