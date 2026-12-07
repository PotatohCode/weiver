---
name: route
description: Entry point for rigorous multi-step work of any kind - plans, decisions, projects, AI projects, investigations, fixes. Classifies the task and stakes tier, loads the matching playbook verbatim into the task list, and runs it through independent verification. Use when the user types /route or asks for rigorous, verified, or high-stakes work.
argument-hint: "[task] [tier 0|1|2]"
---

# Route

Stays active for follow-ups ("continue", "do it", "keep going") until the user says "new task". If the user changes subject without saying it, ask whether this is a new task.

## 0. Load the rules

Read `${CLAUDE_PLUGIN_ROOT}/RULES.md` once per session, unless its contents are already in context (for example, imported from `CLAUDE.md`). Every step below follows it.

## 1. Classify

| Type | Signals | Playbook |
|---|---|---|
| plan | plan, roadmap, rollout, strategy, schedule, launch, migration plan | `playbooks/plan.md` |
| decision | choose, compare options, should we, recommend, trade-off, buy vs build | `playbooks/decision.md` |
| project | build or change a deliverable people use: app, tool, automation, pipeline, spreadsheet model, document set, SOP, course | `playbooks/project.md` |
| ai-project | prompt, agent, RAG, classifier, extraction, model choice, fine-tune, eval, AI feature | `playbooks/ai-project.md` |
| investigate | explain, how does, why is, audit, no changes wanted | `playbooks/investigate.md` |
| fix | an existing output is wrong, broken, or regressed | `playbooks/fix.md` |

- Mixed requests: choose by the final deliverable and note the secondary type.
- User away or long unattended run: also apply `playbooks/autonomous.md`.
- Tier comes from the tier table in `${CLAUDE_PLUGIN_ROOT}/RULES.md`. A tier the user names wins.

Announce in one line: `Type: <type> · Tier: <n> · Reason: <why>`.

## 2. Load the playbook

1. Read the playbook file from this skill's directory.
2. Create one task per step, copying the step text verbatim. Never merge, shorten, reorder, or drop steps.
3. Steps tagged `[T2]` are skipped at T1. A skipped step stays in the list, marked completed as `SKIPPED: tier 1` or another reason.
4. At T0, skip the playbook. Do the work with a self-check and say it was self-checked only.

## 3. Open a run record (T1+)

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/runs.py" init "<short-slug>"
```

This prints the run directory. All other skills write into it.

## 4. Execute

- Invoke each named skill (`/weiver:frame`, `/weiver:ground`, `/weiver:prove`, …) when its step arrives.
- Log every non-trivial decision:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/runs.py" log <run-dir> <phase> "<decision>" "<reason>" "<evidence>" "<result>"
```

- If the work reveals the wrong type or tier, say so, log it, and reload the right playbook, keeping completed steps.

If `python3` is not found (common on Windows), use `python` or `py -3` instead.

Shared scripts in `${CLAUDE_SKILL_DIR}/scripts/` (run with `--help`):
- `runs.py`: run records (init, log, check)
- `decision_matrix.py`: weighted scoring and sensitivity for decisions
- `eval_harness.py`: runs an AI system over JSONL cases N times, grades, and compares to a baseline

## 5. Finish

1. Write `report.md` in the run dir with the verdict table from `/weiver:prove`: `| ID | Criterion | Verdict | Evidence | Note |`.
2. Run the check. It must pass before reporting done:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/runs.py" check <run-dir>
```

3. If the frame's Consumer names anyone besides the user, or the user asks for a shareable report, write a clean copy (no Evidence column, run paths or verification section). The command fails if any path remains:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/runs.py" export <run-dir> <out.md>
```

4. Report to the user per "Reporting to the user" in `${CLAUDE_PLUGIN_ROOT}/RULES.md`.
