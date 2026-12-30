# Week 2 Midterm Scorecard — Auditing an AI Analyst

Reports: Infosys (383 pages, 1398 chunks) and Reliance (147 pages, 1030 chunks)
Embedding model: BAAI/bge-small-en-v1.5 (384 dimensions), FAISS IndexFlatIP
LLM: Qwen/Qwen2.5-1.5B-Instruct, do_sample=False, top-k = 5, chunk size 200, overlap 40

## Headline results (20 questions)
| Metric | Baseline |
|---|---|
| Retrieval Hit@1 | 0.300 |
| Retrieval Hit@3 | 0.450 |
| Retrieval Hit@5 | 0.550 |
| MRR | 0.383 |
| Numeric accuracy | 0.235 |
| Citation accuracy | 0.050 |
| Questions evaluated | 20 |

## By question type
| Type | Hit@1 | Hit@3 | Hit@5 | MRR | Numeric | Citation |
|---|---|---|---|---|---|---|
| comparison | 0.000 | 0.250 | 0.250 | 0.083 | 0.000 | 0.000 |
| numeric | 0.571 | 0.714 | 0.714 | 0.643 | 0.571 | 0.000 |
| ratio | 0.333 | 0.333 | 0.667 | 0.417 | 0.000 | 0.000 |
| text | 0.000 | 0.333 | 0.333 | 0.111 | - | 0.333 |
| trap | 0.333 | 0.333 | 0.667 | 0.417 | 0.000 | 0.000 |

## E1 chunk-size experiment (retrieval only)
| Chunk size | Hit@5 | MRR |
|---|---|---|
| 100 | 0.600 | 0.402 |
| 200 | 0.550 | 0.383 |
| 400 | 0.550 | 0.450 |
Smaller chunks find the gold page more often; larger chunks rank it higher when found.

## Five failure cases
- Q001: generation failure. Gold page 33 not retrieved, answer number correct from page 287, but no citation given.
- Q002: retrieval failure. Gold page 101 not retrieved, model still gave 9.8% (gold 9.748%).
- Q009: retrieval failure. Gold page 34 not retrieved, model still gave correct 1,55,967.
- Q013: retrieval failure. Gold page 42 not retrieved, model still named Nandan M. Nilekani, possibly from its own knowledge.
- Q015: retrieval failure. Gold page 287 not retrieved, model calculated wrong margin 29.21% (gold 16.498%).

## Week 3 plan
Try hybrid search (BM25 + embeddings) and re-ranking to improve Hit@5, and a stricter citation prompt, since citation accuracy is only 0.050.