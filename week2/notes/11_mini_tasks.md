# End-of-week mini tasks

These tasks, including the midterm write-up, will take around 6 to 8 hours in total. They are designed to build understanding, not to test you.

- [ ] **Task 1: Build the index** for at least 2 reports.
  *Does `index.ntotal` match your number of chunks?*
- [ ] **Task 2: Try the toy example** from [04_embeddings.md](04_embeddings.md) with NumPy: compute the dot products of the three toy vectors yourself.
  *Do you get 0.74 and 0.18?*
- [ ] **Task 3: Check retrieval by hand.** For 10 of your gold questions, see whether the correct page appears in the top 5 results. Count how many you got.
  *This is your first "retrieval hit rate".*
- [ ] **Task 4: Experiment with chunk size.** Try 100, 200 and 400 words and compare your hit counts from Task 3.
  *Which size wins? Why do you think so?*
- [ ] **Task 5: Run the full baseline** on all your gold questions and save `baseline_results.csv`.
- [ ] **Task 6: Study 5 wrong answers.** For each, decide: was it a *retrieval failure* (the right page was not retrieved) or a *generation failure* (the right page was there but the answer was wrong)? Also note whether it fell into a trap from Week 1 (units, fiscal year, scope, table).
  *Write one line for each.*
- [ ] **Task 7: Measure retrieval.** Compute Hit@1, Hit@3, Hit@5 and MRR on your full question set ([08_run_and_measure.md](08_run_and_measure.md)).
  *Which is bigger, Hit@1 or Hit@5? What does the gap tell you?*
- [ ] **Task 8: Run experiment E1.** Compare at least 3 chunk sizes and fill in the log table ([09_experiments.md](09_experiments.md)).
  *Does the best chunk size change if you look at MRR instead of Hit@5?*
- [ ] **Task 9: Package your midterm.** Fill in the one-page accuracy scorecard, add a README and check everything against the rubric ([12_midterm.md](12_midterm.md)).
  *Ask a friend to follow your README from scratch. Where do they get stuck?*

> ✅ Do not try to fix everything this week. Next week you go deeper: a stricter evaluation harness, hybrid search and re-ranking.

---

Next: [12_midterm.md](12_midterm.md)
