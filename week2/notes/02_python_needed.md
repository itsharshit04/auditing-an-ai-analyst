# Python you need this week

We need three new ideas: **NumPy arrays**, **list comprehensions** and **reading JSON files**. Everything else was in Week 1.

Run the examples yourself: [../code/01_numpy_and_lists.py](../code/01_numpy_and_lists.py).

---

## NumPy arrays: fast lists of numbers

Embeddings are lists of numbers, and NumPy is the standard library for handling them quickly.

```py
import numpy as np

a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])

print(a + b)            # [5. 7. 9.]
print(a * 2)            # [2. 4. 6.]
print(np.dot(a, b))     # 32.0  (1*4 + 2*5 + 3*6)
print(a.shape)          # (3,)
```

A **2D array** is a table of numbers. This is exactly how a whole set of embeddings is stored: one row per chunk, one column per dimension.

```py
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape)          # (2, 3) → 2 rows, 3 columns
```

> 📝 `shape` is the most useful debugging tool in this whole project. When something breaks, print the shape first.

---

## List comprehensions: a short way to build lists

```py
chunks = [{"text": "Revenue was high", "page": 5},
          {"text": "Debt reduced", "page": 9}]

# long way
texts = []
for c in chunks:
    texts.append(c["text"])

# short way (same result)
texts = [c["text"] for c in chunks]
print(texts)    # ['Revenue was high', 'Debt reduced']
```

---

## Reading JSON files

```py
import json

with open("report_pages.json", encoding="utf-8") as f:
    pages = json.load(f)

print(len(pages))          # number of pages
print(pages[141]["page"])  # 142
```

`pages[141]` is the 142nd page because Python counts from 0. This is why **page = position + 1**.

---

Next: [03_chunking.md](03_chunking.md)
