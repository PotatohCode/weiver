# Verifier template: plans and decisions

Covers: project plans, rollouts, roadmaps, strategies, migration plans, decision memos, option comparisons.

**Output map components:** each load-bearing section, such as goal, requirements, options, criteria and weights, recommendation, milestones, budget, risks, assumptions register, and kill criteria.

## Launch/Open
Open the final format the consumer will read: document, deck, or exported PDF. For a rendered format, render it and inspect the pages.

## Health check
- The document opens.
- All sections in the output map exist.
- Linked attachments and sources resolve.

## Required checks (a FAIL blocks "done")

| ID | Check | Method | Evidence file |
|---|---|---|---|
| PD1 | Goal fidelity | Cold read: using only the document, restate the goal, the decision/plan, and the asks in at most 5 sentences. Compare with `frame.md`. | `PD1-cold-read.md` |
| PD2 | Requirement coverage | Map every requirement and constraint in `frame.md` to the place that satisfies it. Any unmapped item is a FAIL. | `PD2-coverage.md` |
| PD3 | Traceability | Extract every factual claim and number. Each must cite a source or be labeled an estimate with its basis. Open the sources (all at T2, at least 30% at T1) and compare. | `PD3-claims.csv` |
| PD4 | Arithmetic | Recompute every total, duration, capacity, cost, and score with a script. | `PD4-recalc.py`, `PD4-output.txt` |
| PD5 | Internal consistency | Dates, owners, amounts, and names agree across sections. No task starts before its dependency ends. | `PD5-consistency.md` |
| PD6 | Assumptions register | Every load-bearing assumption in the text appears in the register with a status and an impact. List any that are missing. | `PD6-assumptions.md` |
| PD7 | Options & criteria (decisions) | At least 2 real options plus do-nothing. Decision-log timestamps show criteria and weights were fixed before scoring. | `PD7-options.md` |
| PD8 | Sensitivity (decisions) | Run `checks/decision_matrix.py` with ±20% weights and estimate ranges. Report every flip; the memo must mention them. | `PD8-sensitivity.txt` |
| PD9 | Executability (plans) | Every milestone has an owner, date, exit criteria, and evidence of done. The critical path is identified. | `PD9-milestones.md` |
| PD10 | Kill/pivot criteria | Observable stop or change conditions and a review date are present. | `PD10-kill.md` |

## Advisory checks (reported, not blocking)

| ID | Check | Method |
|---|---|---|
| PA1 | Pre-mortem coverage | Independently assume failure at the review date and list the top 5 causes. Flag causes with no mitigation. |
| PA2 | Reversibility | The stated reversibility matches the actions (e.g. signed contracts and data deletion are one-way). |
| PA3 | Audience fit | JUDGED against a rubric: the named audience can act on it without a meeting. |

## Clean up
Delete temporary renders and scratch copies created by this run. Keep evidence files.
