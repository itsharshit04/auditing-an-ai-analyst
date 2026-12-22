"""Week 2, file 3 (optional): keyword search with BM25, to compare with embedding search.

BM25 matches exact words, like a smarter Ctrl+F. In Week 3 you combine it with embeddings.

Run it:  python week2/code/03_bm25_preview.py "consolidated revenue from operations FY25"
Needs:   pip install rank-bm25 numpy      and a chunks.json made by src/chunking.py

Status: written from the Week 2 notes but NOT yet run by the mentor, because rank-bm25 was not
available in the build environment. If it fails for you, tell your mentor.
"""
import json
import sys

import numpy as np
from rank_bm25 import BM25Okapi

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

tokenized = [c["text"].lower().split() for c in chunks]
bm25 = BM25Okapi(tokenized)


def keyword_retrieve(query, k=5):
    scores = bm25.get_scores(query.lower().split())
    top = np.argsort(scores)[::-1][:k]          # positions of the k highest scores
    return [{**chunks[i], "score": float(scores[i])} for i in top]


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "consolidated revenue from operations FY25"
    for h in keyword_retrieve(question):
        print("Page", h["page"], round(h["score"], 2))
