---
name: verify-plan-decision
description: Verify plans, roadmaps and decision memos (option comparisons, recommendations) produced in a /route run. Covers goal fidelity, coverage of frame.md, traceability, arithmetic, consistency, options/criteria, sensitivity, kill criteria.
---

Inputs: the memo/plan path(s), `frame.md`, the run's `decision-log.tsv`, and an evidence directory.

## 1. Launch/Open
Read the memo as its consumer would, in its final format (markdown is the final format unless the frame says otherwise). Read `frame.md` only after the PD1 cold read.

## 2. Health check
All output-map sections exist in the memo (see `output-map/README.md`). Any file the memo references exists.

## 3. Drive: required checks (FAIL blocks done)
| ID | Check | Method | Evidence file |
|---|---|---|---|
| PD1 | Goal fidelity | Before reading frame.md, restate decision, recommendation and asks in ≤5 sentences; then compare with frame.md. | `PD1-cold-read.md` |
| PD2 | Requirement coverage | Map every "Done means" item and constraint in frame.md to the memo location. Unmapped = FAIL. | `PD2-coverage.md` |
| PD3 | Traceability | List every factual claim/number; each needs a source or "estimate (basis)". Open ≥30% of sources (T1) / all (T2) and compare. Recompute numbers derived from local data files with code. | `PD3-claims.csv` |
| PD4 | Arithmetic | Recompute every score, total, duration with a script. | `PD4-recalc.py`, `PD4-output.txt` |
| PD5 | Internal consistency | Dates, numbers, names agree across sections; no step before its dependency. | `PD5-consistency.md` |
| PD6 | Assumptions | Every load-bearing assumption is stated with impact. List missing ones. | `PD6-assumptions.md` |
| PD7 | Options & criteria | ≥2 real options + do-nothing. Run `python3 "${CLAUDE_SKILL_DIR}/checks/criteria_before_scoring.py" <decision-log.tsv>`. | `PD7-options.md` |
| PD8 | Sensitivity | Run `python3 "${CLAUDE_PLUGIN_ROOT}/skills/route/scripts/decision_matrix.py"` on the run's matrix JSON (±20% weights, ranges). Every flip must be mentioned in the memo. | `PD8-sensitivity.txt` |
| PD9 | Executability (plans or plan sections) | Each step has date, exit criterion; critical path identified. | `PD9-milestones.md` |
| PD10 | Kill/pivot criteria | Observable change condition and review date present. | `PD10-kill.md` |

If `python3` is not found (common on Windows), use `python` or `py -3` instead.

Advisory (not blocking): PA1 independent pre-mortem (top 5 causes, flag unmitigated); PA2 reversibility matches actions; PA3 audience fit (JUDGED, rubric: consumer can act without a meeting).

Verdicts: PASS / FAIL / UNVERIFIED / JUDGED only, per check, with evidence file.

## 4. Capture evidence
Write each evidence file, named by check ID, in the evidence directory given. Return a table `| ID | Criterion | Verdict | Evidence | Note |`.

## 5. Clean up
Delete only scratch files this run created outside the evidence directory.
