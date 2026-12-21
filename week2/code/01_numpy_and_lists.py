"""Week 2, file 1: NumPy arrays, list comprehensions and reading JSON.

Run it:  python week2/code/01_numpy_and_lists.py
Needs:   pip install numpy
"""
import json
import tempfile
from pathlib import Path

import numpy as np

print("--- NumPy arrays ---")
a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])
print(a + b)             # [5. 7. 9.]
print(a * 2)             # [2. 4. 6.]
print(np.dot(a, b))      # 32.0   (1*4 + 2*5 + 3*6)
print(a.shape)           # (3,)

m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape)           # (2, 3) -> 2 rows, 3 columns. Embeddings are stored like this.

print("\n--- List comprehensions ---")
chunks = [{"text": "Revenue was high", "page": 5},
          {"text": "Debt reduced", "page": 9}]

texts = []                                   # the long way
for c in chunks:
    texts.append(c["text"])
print(texts)

texts = [c["text"] for c in chunks]          # the short way, same result
print(texts)

print("\n--- Reading a JSON file ---")
# A tiny stand-in for report_pages.json so this file runs on its own.
pages = [{"page": i + 1, "text": f"text of page {i + 1}"} for i in range(150)]
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "report_pages.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(pages, f)
    with open(path, encoding="utf-8") as f:
        pages = json.load(f)

print(len(pages))            # 150
print(pages[141]["page"])    # 142  (position 141 is page 142: page = position + 1)
