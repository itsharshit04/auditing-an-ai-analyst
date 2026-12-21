"""Step 1 (Week 2): cut every page into overlapping chunks.

A chunk never crosses a page boundary in this version, so a table that continues onto the
next page is split. Remember this when you analyse failures.

Usage:
    python src/chunking.py
    python src/chunking.py --size 400 --overlap 80
"""
import argparse
import json

from config import CHUNK_OVERLAP, CHUNK_SIZE, CHUNKS_JSON, PAGES_JSON


def chunk_page(text, page_no, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        piece = " ".join(words[start:start + size])
        chunks.append({"text": piece, "page": page_no})
        start += size - overlap
    return chunks


def build_chunks(pages, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    for p in pages:
        if p["text"].strip():
            chunks.extend(chunk_page(p["text"], p["page"], size, overlap))
    return chunks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--size", type=int, default=CHUNK_SIZE)
    parser.add_argument("--overlap", type=int, default=CHUNK_OVERLAP)
    args = parser.parse_args()

    with open(PAGES_JSON, encoding="utf-8") as f:
        pages = json.load(f)
    chunks = build_chunks(pages, args.size, args.overlap)
    with open(CHUNKS_JSON, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False)
    print("Total chunks:", len(chunks))
    print(chunks[0])
