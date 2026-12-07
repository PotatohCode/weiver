# Verifier template: projects

Covers any deliverable people use: software, CLI, automation, integration, data pipeline, spreadsheet model, dashboard, document set, template system, SOP, course.

**Output map components:** one entry per user-facing capability, flow, command, output file, section, or procedure.

## Launch/Open
- Start from a clean state: a fresh checkout or copy, a new environment, and only the documented setup steps.
- Record every step you run in `PJ1-setup.log`.
- A step you needed that isn't in the docs is a FAIL for PJ1 (docs gap).

## Health check
- It starts or opens without errors.
- Record versions, config, and environment in `health.md`.

## Drive (consume as the user)

For each output-map entry: reach it the way the consumer does, perform the job, and observe the proof state.

| Kind | How to drive | Evidence |
|---|---|---|
| Software, CLI, automation | Run the real command or flow with realistic input | stdout/stderr, exit codes, produced files |
| Web or GUI | Drive in a real browser (Playwright, installed in the workspace) | screenshots, console errors, network failures |
| Integration or API | Call the real endpoint in a test/sandbox account | request/response pairs |
| Data pipeline | Run on a real sample | row counts in/out per stage, schema check, 5 records traced end to end |
| Spreadsheet model | Recalculate; audit formulas for hardcoded values and broken references; set inputs at their edges | independent recomputation of key outputs |
| Documents, SOP, course | Render the final format and inspect pages; follow the procedure literally as a newcomer | page images, a step log, dead links |

## Required checks (a FAIL blocks "done")

| ID | Check | Evidence file |
|---|---|---|
| PJ1 | Clean-start setup works from the docs alone | `PJ1-setup.log` |
| PJ2 | Every acceptance criterion in `frame.md` passes on the real thing | `PJ2-<criterion>.*` |
| PJ3 | Invariants from the baseline are unchanged (diff of captured outputs) | `PJ3-diff.txt` |
| PJ4 | Error paths behave: bad input, missing file, empty data, no permission all produce a clear message and no corruption | `PJ4-errors.md` |
| PJ5 | Output-map entries touched by the change are re-verified | `PJ5-map.md` |

## Advisory checks

| ID | Check |
|---|---|
| PJA1 | Performance vs baseline, measured (timings, sizes), not judged by feel |
| PJA2 | Secrets in files, personal data in logs, data sent to unexpected places |
| PJA3 | Maintainer view: a new maintainer can find where each capability lives |

## Clean up
Remove only what this run created: temporary directories, test records, sandbox objects, and running processes.
