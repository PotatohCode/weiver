---
name: prove
description: Verify any output (plan, decision memo, project, AI system, document, analysis) independently before calling it done. Spawns the verifier agent with fresh context to consume the artifact the way its user would and return per-criterion verdicts with evidence. Use before reporting any tier 1+ work as complete.
argument-hint: "[artifact path(s)] [verifier name]"
---

## 1. Gather inputs

- The artifact path(s)
- `frame.md`: done criteria and invariants
- `baseline.md`, if any
- A domain verifier skill `verify-<name>`. Look in `.claude/skills/`, `~/.claude/skills/`, and this plugin's `skills/` folder (it ships `verify-plan-decision`).

If there's no verifier:
- The output type recurs (a project you'll keep changing, plans or decisions you make regularly, an AI system): run `/weiver:create-verifier` first.
- It's a one-off: the verifier derives checks from `frame.md` and the evidence table in `${CLAUDE_PLUGIN_ROOT}/RULES.md`, and says so.

## 2. Spawn `weiver:verifier`

Give it only:
- The artifact paths
- The paths to `frame.md` and the baseline
- The verifier skill name
- The evidence directory: `<run>/evidence/`

Do not include your reasoning, the draft history, or claims about what works.

For a unit-level prove (one step of a project), name the criteria in scope.

## 3. Handle verdicts

- Don't edit verdicts.
- **FAIL**: find the root cause, fix it, and re-prove only the affected criteria. After 3 loops, stop and report the remaining FAILs.
- **UNVERIFIED**: supply what's needed (data, access, a human label) and re-prove, or carry the item into the final report.
- **JUDGED**: report as judged, with the rubric line. Never upgrade it to PASS.

## 4. Record

Copy the verdict table into `report.md`:

`| ID | Criterion | Verdict | Evidence | Note |`

Evidence paths are relative to the run directory. If `/weiver:route` is active, run its `runs.py check`.
