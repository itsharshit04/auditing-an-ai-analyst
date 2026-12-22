"""Step 4 (Week 2): find the top-k chunks for a question.

Usage:
    python src/retrieve.py "What was the consolidated revenue from operations in FY25?"
"""
import json
import sys

import numpy as np

from config import CHUNKS_JSON, EMBED_MODEL, INDEX_FILE, TOP_K


class Retriever:
    def __init__(self, model_name=EMBED_MODEL):
        import faiss
        from sentence_transformers import SentenceTransformer
        self.model = SentenceTransformer(model_name)
        self.index = faiss.read_index(str(INDEX_FILE))
        with open(CHUNKS_JSON, encoding="utf-8") as f:
            self.chunks = json.load(f)
        assert self.index.ntotal == len(self.chunks), "re-run chunking and embed_index in order"

    def retrieve(self, query, k=TOP_K):
        q = self.model.encode([query], normalize_embeddings=True)     # note the list brackets
        q = np.array(q, dtype="float32")
        scores, ids = self.index.search(q, k)
        return [{**self.chunks[i], "score": float(s)} for s, i in zip(scores[0], ids[0])]


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "What was the consolidated revenue from operations in FY25?"
    for h in Retriever().retrieve(question):
        print(f"Page {h['page']}  score={h['score']:.3f}")
        print(h["text"][:200])
        print()
