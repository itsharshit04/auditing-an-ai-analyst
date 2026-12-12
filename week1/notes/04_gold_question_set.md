# 8. Building the Gold-Standard Question Set

A **gold-standard set** is a list of questions where *you* already know the correct answer, verified directly from the PDF. Later you run your AI on these questions and mark it right or wrong. This is the most valuable thing you build in the whole project, because a system is only as trustworthy as the test you gave it.

## Types of questions

| Type | Example | What it tests |
| --- | --- | --- |
| Numeric lookup | "What was the consolidated PAT in FY25?" | Finding the right page and reading a table |
| Multi-year comparison | "By what % did revenue grow from FY24 to FY25?" | Two facts plus arithmetic |
| Ratio calculation | "What was the debt-to-equity ratio at 31 March 2025?" | Multi-step reasoning |
| Text / disclosure | "What are the main risks the company lists?" | Qualitative retrieval |
| Trap question | "What was the standalone revenue?" (when consolidated is also in the report) | Failure modes from the traps |

## Template

Create a CSV with these columns (see `data/questions_template.csv` and `data/sample_questions.csv`):

`id, question, company, fiscal_year, type, gold_answer, unit, page, scope, notes`

## Rules for a good question

1. **Always say the fiscal year.** "FY25", never "last year".
2. **Always say the scope.** Standalone or consolidated.
3. **Always note the page number** where the answer lives.
4. **Only one correct answer.** No opinion questions.
5. **Include at least one question for each trap.**
6. **Write the gold answers yourself from the PDF.** Never ask an AI to produce them. That would defeat the purpose.

## Target mix for your 20 questions

| Type | How many |
| --- | --- |
| Numeric lookup | 7 |
| Multi-year comparison | 4 |
| Ratio calculation | 3 |
| Text / disclosure | 3 |
| Trap question | 3 |

Spread them across **at least 2 companies** and **at least 2 fiscal years**.

## A worked example: from PDF to gold row

1. **Find the page.** Say the consolidated Statement of Profit and Loss is on PDF page 212.
2. **Pin the question down:** "What was the consolidated revenue from operations for FY25, in ₹ crore?" It names the line item, the scope, the year and the unit.
3. **Read the number yourself** from the table, and check the table header for the unit.
4. **Fill the row:** `fiscal_year = FY25`, `type = numeric`, `gold_answer = 240000`, `unit = ₹ crore`, `page = 212`, `scope = consolidated`, `notes = "PDF page; header says ₹ in crore"`.
5. **Check it once more.** A wrong gold answer makes a correct system look bad.

(All numbers in this example are made up.)

## Mistakes to avoid

- Copying the printed page number instead of the PDF position.
- Leaving out the unit, or mixing lakh and crore across rows.
- Asking "what was the profit?" Which profit? Name the exact line item.
- Putting two questions into one row.
- Using an AI to write the gold answers. Your evaluation would then be circular.
