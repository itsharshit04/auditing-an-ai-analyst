"""Step 5 (Week 2): the analyst. Retrieve the best chunks, then let an open-source LLM answer.

Usage:
    python src/answer.py "What was the consolidated revenue from operations in FY25?"
"""
import sys

from config import LLM_MODEL, TOP_K
from retrieve import Retriever

SYSTEM_PROMPT = (
    "You are a financial analyst assistant. Answer ONLY using the context. "
    "State the number with its unit and fiscal year, and cite the page as "
    "'Source: p. N'. If the context does not contain the answer, say "
    "'Not found in the provided context.'"
)


class Analyst:
    def __init__(self):
        from transformers import pipeline
        self.retriever = Retriever()
        self.generator = pipeline("text-generation", model=LLM_MODEL, device_map="auto")

    def answer(self, question, k=TOP_K):
        hits = self.retriever.retrieve(question, k)
        context = "\n\n".join(f"[Page {h['page']}]\n{h['text']}" for h in hits)
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ]
        # do_sample=False makes the answer deterministic, which fair evaluation needs
        out = self.generator(messages, max_new_tokens=200, do_sample=False)
        return out[0]["generated_text"][-1]["content"], hits


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "What was the consolidated revenue from operations in FY25?"
    reply, hits = Analyst().answer(question)
    print(reply)
    print("Retrieved pages:", [h["page"] for h in hits])
