---
name: baseline
description: Snapshot the current state of something before changing it (numbers, structure, behavior, wording, or eval scores) so later changes can be compared and regressions caught. Use before revising a plan, document, project, dataset, or AI system.
---

Write `baseline.md` and supporting files in `baseline/` inside the run directory.

## What to capture

| Output | Capture |
|---|---|
| Plan or memo | A copy of the current version, its section list, and every number with its total |
| Project | The observable behaviors that must be preserved, captured by running them: outputs, screenshots, exported files |
| Spreadsheet or model | Key outputs for 3 input sets (typical, low, high) |
| Dataset or pipeline | Row counts, schema, and 5 sample records per stage |
| AI system | Results from the route skill's `scripts/eval_harness.py --save-baseline`, plus config (model id, prompt hash, temperature, tools, date) |

`baseline.md` records:
1. What was captured, when, and the exact commands or steps, so it can be re-run.
2. The invariants: what must be identical after the change.
3. What could not be captured, and why.

## Rules

- Capture by running or reading the real thing, never from memory.
- Save raw outputs as files. Summaries alone aren't a baseline.
