# Key terms

Come back to this page whenever a word in Week 2 is unfamiliar.

| Term | What it means | Example |
| --- | --- | --- |
| **Chunk** | A small piece of a document that gets indexed separately. | 200 words from one page |
| **Embedding** | A list of numbers that represents the *meaning* of a piece of text. | "revenue" and "turnover" get similar numbers |
| **Vector** | Another word for that list of numbers. | `[0.12, -0.5, 0.33, ...]` |
| **Dimension** | The length of the vector. | Our model uses 384 numbers per chunk |
| **Vector index** | A structure that finds the closest vectors quickly. | FAISS |
| **Cosine similarity** | A score for how similar two vectors are. 1 = same meaning, 0 = unrelated. | 0.82 = very similar |
| **top-k** | The k best matches returned for a question. | k = 5 means the 5 closest chunks |
| **Prompt** | The full text we send to the LLM: instructions, retrieved chunks and the question. | |
| **Context window** | How much text the LLM can read at one time. | Small models handle a few thousand words |
| **Hallucination** | The model states something not supported by the context. | A revenue figure that appears nowhere in the PDF |
| **Citation** | Pointing to where an answer came from. | "Source: p. 142" |

## Extra terms for measuring your system

| Term | What it means | Example |
| --- | --- | --- |
| **Gold page** | The page where you verified that the answer lives. It is the `page` column in your question set. | Page 142 |
| **Hit@k** | The share of questions whose gold page appears among the top k retrieved chunks. | 12 of 20 questions → Hit@5 = 0.60 |
| **MRR (Mean Reciprocal Rank)** | The average of 1 ÷ (rank of the first correct chunk). It rewards putting the right chunk near the top. | Rank 1 → 1.0, rank 4 → 0.25, missing → 0 |
| **BM25** | A classic keyword-matching score, like a smarter Ctrl+F. You get a preview in [09_experiments.md](09_experiments.md). | |
| **Hybrid search / re-ranking** | Mixing keyword and embedding search, then re-ordering the results. Week 3. | |

---

Next: [02_python_needed.md](02_python_needed.md)
