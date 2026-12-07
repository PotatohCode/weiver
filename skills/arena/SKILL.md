---
name: arena
description: Run 2-3 independent attempts at the same brief (plan shapes, decision recommendations, project designs, prompt or pipeline variants), have a judge score them against a private rubric, then build one result from the best base plus the strongest ideas from the others. Use for tier 2 choices where the first idea is unlikely to be the best.
argument-hint: "[brief or path to frame.md]"
---

1. **Brief.** Write `<run>/arena/brief.md`: the task, inputs, constraints, and output format. All candidates get the same brief.
2. **Private rubric.** Write `<run>/arena/rubric.md`. Don't show it to candidates. Use 4–6 criteria taken from the frame's "Done means", each with anchors for scores 1, 3, and 5, plus weights. Log the rubric in the decision log before any candidate runs.
3. **Candidates.** Spawn 2–3 `weiver:producer` agents in parallel. Each gets the brief only and its own output path (`<run>/arena/A/`, `B/`, `C/`). Use different per-call models where possible. Each must also write "alternatives I rejected and why" in its `NOTES.md`.
4. **Judge.** Relabel the candidates in shuffled order, with no model names. Spawn `weiver:judge` with the rubric and all candidates.
5. **Read everything.** Read every candidate yourself, end to end. Don't rely only on the judge.
6. **Synthesize.** Pick a base. Don't decide by vote. List the ideas to fold in from the other candidates and build the synthesis.
7. **Read the signal.**
   - Candidates converge: record this as evidence the shape is robust.
   - Candidates diverge wildly: the brief is underspecified. Fix the brief (ask the user if they're present) and rerun once.
8. **Log.** Record the base chosen, the ideas folded in, and why.
