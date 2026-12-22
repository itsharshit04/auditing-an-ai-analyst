# Step 5: Adding the LLM

We use a small, **open-source** instruction-tuned model through Hugging Face `transformers`. No paid API and no API key needed.

## Setup

```bash
pip install transformers accelerate torch
```

> ⚠️ **Hardware:** small models (1.5B to 3B parameters) run fine on a free Colab or Kaggle GPU. On a CPU-only laptop they work but are slow (about a minute per answer).
>
> **To use a free GPU on Colab:** colab.research.google.com → Runtime → Change runtime type → choose a GPU. Then upload your `report_pages.json` and `questions.csv`.

## The code

```py
from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="Qwen/Qwen2.5-1.5B-Instruct",
    device_map="auto",
)

def answer(question, k=5):
    hits = retrieve(question, k)
    context = "\n\n".join(f"[Page {h['page']}]\n{h['text']}" for h in hits)

    messages = [
        {"role": "system", "content":
            "You are a financial analyst assistant. Answer ONLY using the context. "
            "State the number with its unit and fiscal year, and cite the page as "
            "'Source: p. N'. If the context does not contain the answer, say "
            "'Not found in the provided context.'"},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ]

    out = generator(messages, max_new_tokens=200, do_sample=False)
    return out[0]["generated_text"][-1]["content"], hits

reply, hits = answer("What was the consolidated revenue from operations in FY25?")
print(reply)
```

## What does each part do?

| Code | What it does |
| --- | --- |
| `pipeline("text-generation", model=...)` | Downloads the model (first time only, about 3 GB) and prepares it. |
| `device_map="auto"` | Uses the GPU if you have one, otherwise the CPU. |
| `retrieve(question, k)` | Finds the top-k chunks (Step 4). |
| `context = "\n\n".join(...)` | Joins the chunks into one block of text, each labelled with its page. |
| `messages = [...]` | The prompt: a *system* message with the rules and a *user* message with the context and question. |
| `max_new_tokens=200` | Caps the answer length. |
| `do_sample=False` | Makes the model deterministic: the same question gives the same answer. This is essential for fair evaluation. |
| `out[0]["generated_text"][-1]["content"]` | Pulls out just the model's reply. |

## Why the prompt is written this way

Prompts are a big deal in RAG. Each instruction fixes a specific problem:

| Instruction | Why it is there |
| --- | --- |
| "Answer ONLY using the context" | Reduces made-up facts. |
| "with its unit and fiscal year" | Targets the unit and fiscal-year traps from Week 1. |
| "cite the page as 'Source: p. N'" | Makes every answer checkable. |
| "Not found in the provided context" | Gives the model an honest way out so it does not guess. |

> 🔍 Example output (illustrative)

```txt
The consolidated revenue from operations in FY25 was ₹1,62,990 crore. Source: p. 142
```

> ⚠️ **Do not just trust it.** Open the PDF and check. Is the number right? Is the unit right? Is it really on page 142? You will do this systematically in Week 3.

> 🎉 **You have just built your analyst.** The `answer()` function is it: it takes a question, uses the search you built in Steps 1 to 4 to find the best pages, hands them to the LLM, and returns an answer with a page citation. It is a basic version on purpose. In the next notes you measure how well it works, and in Weeks 3 and 4 you improve it.

## The same code as a script

[`src/answer.py`](../../src/answer.py) holds the prompt and an `Analyst` class:

```bash
python src/answer.py "What was the consolidated revenue from operations in FY25?"
```

---

Next: [08_run_and_measure.md](08_run_and_measure.md)
