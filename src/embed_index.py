"""Steps 2 and 3 (Week 2): embed every chunk and store the vectors in a FAISS index.

The position of a vector in the index equals the position of its chunk in chunks.json.
That link is how a search result turns back into a page number.

Usage:
    python src/embed_index.py
"""
import json

import numpy as np

from config import CHUNKS_JSON, EMBED_MODEL, EMBEDDINGS_NPY, INDEX_FILE


def embed_texts(model, texts):
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=True)
    return np.array(embeddings, dtype="float32")        # FAISS needs float32


def build_index(embeddings):
    import faiss
    index = faiss.IndexFlatIP(embeddings.shape[1])      # inner product = cosine for normalised vectors
    index.add(embeddings)
    return index


if __name__ == "__main__":
    import faiss
    from sentence_transformers import SentenceTransformer

    with open(CHUNKS_JSON, encoding="utf-8") as f:
        chunks = json.load(f)

    model = SentenceTransformer(EMBED_MODEL)
    embeddings = embed_texts(model, [c["text"] for c in chunks])
    print("Embeddings shape:", embeddings.shape)

    index = build_index(embeddings)
    assert index.ntotal == len(chunks), "index and chunks are out of step"
    print("Vectors in index:", index.ntotal)

    np.save(EMBEDDINGS_NPY, embeddings)
    faiss.write_index(index, str(INDEX_FILE))
    print(f"Saved {EMBEDDINGS_NPY.name} and {INDEX_FILE.name}")
