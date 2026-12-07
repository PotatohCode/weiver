---
name: frame
description: Restate a task in your own words and define "done" as observable evidence before any work starts. Use at the start of any multi-step task, or when a request is vague, arrives as noisy context (pasted threads, screenshots), or is high stakes.
argument-hint: "[task or pasted context]"
---

Write `frame.md` in the active run directory. If there's no run directory, put it in the reply.

```markdown
# Frame: <short title>

## Problem (in my words)
2–4 sentences. No solution yet.

## Consumer
Who uses the output, and for what action or decision.

## Done means
1. <observable criterion> — evidence: <what proves it>
2. ...

## Must not change
Invariants: existing behavior, numbers, commitments, formats.

## Constraints
Time, budget, tools, audience, format, data limits.

## Hypotheses given
The user's theories about cause or solution, recorded as hypotheses rather than facts.

## Open questions
Only questions whose answer changes what gets built.

## Tier
T0 / T1 / T2, with a reason (see the tier table in `${CLAUDE_PLUGIN_ROOT}/RULES.md`).
```

## Rules

- Every "Done means" item must be checkable by someone who didn't do the work. Banned on their own: "works", "looks good", "is clear", "is complete". Replace them with the observation that would show it, e.g. "recomputed totals match", "holdout pass rate ≥ 0.90 mean over 3 runs", "a cold reader restates the decision and its conditions correctly".
- If the user is present and the restatement could be wrong, show it and ask before proceeding. If the user is away, take the most reasonable reading and state it at the top of `frame.md`.
- Don't anchor on the user's diagnosis. Record it under "Hypotheses given".
- Keep it short, one screen at most.
