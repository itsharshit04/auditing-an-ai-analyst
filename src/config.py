"""Paths and model names in one place. Change them here, not inside the other files."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGES_JSON = ROOT / "report_pages.json"
CHUNKS_JSON = ROOT / "chunks.json"
EMBEDDINGS_NPY = ROOT / "embeddings.npy"
INDEX_FILE = ROOT / "index.faiss"
QUESTIONS_CSV = ROOT / "questions.csv"
RESULTS_CSV = ROOT / "results" / "baseline_results.csv"

EMBED_MODEL = "BAAI/bge-small-en-v1.5"
LLM_MODEL = "Qwen/Qwen2.5-1.5B-Instruct"

CHUNK_SIZE = 200      # words per chunk
CHUNK_OVERLAP = 40    # words shared between neighbouring chunks
TOP_K = 5
