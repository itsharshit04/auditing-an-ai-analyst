"""Week 2, file 2: the toy embedding example (Mini Task 2).

Real embedding models do exactly this, with 384 numbers instead of 2.

Run it:  python week2/code/02_toy_embeddings.py
Needs:   pip install numpy
"""
import numpy as np

vectors = {
    "revenue":  np.array([0.9, 0.1]),
    "turnover": np.array([0.8, 0.2]),
    "cricket":  np.array([0.1, 0.9]),
}

pairs = [("revenue", "turnover"), ("revenue", "cricket"), ("turnover", "cricket")]
for x, y in pairs:
    score = float(np.dot(vectors[x], vectors[y]))
    print(f"{x:9s} . {y:9s} = {score:.2f}")

# Expected: revenue . turnover = 0.74 (close), revenue . cricket = 0.18 (far)

# Searching = finding the vector with the highest score against the query.
query = "revenue"
others = [name for name in vectors if name != query]
best = max(others, key=lambda name: np.dot(vectors[query], vectors[name]))
print(f"\nClosest to '{query}': {best}")
