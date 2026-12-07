---
name: create-verifier
description: Create a reusable verification skill (verify-<name>) with an output map and check scripts for a recurring kind of output - plans and decisions, a specific project, or an AI system - so any fresh agent can check work the same way every time. Use when /prove finds no verifier, or at the start of a project that will produce repeated outputs.
argument-hint: "[name] [plan-decision | project | ai-project]"
---

Goal: a verifier any fresh agent can run without this conversation. A verifier is infrastructure: it gets maintained like any other tool.

## 1. Pick the template

Read one of the templates in `${CLAUDE_SKILL_DIR}/templates/`:
- `plan-decision.md`: plans, roadmaps, strategies, decision memos
- `project.md`: any deliverable people use (software, automation, pipeline, spreadsheet model, document set, SOP, course)
- `ai-project.md`: prompts, agents, RAG, classifiers, extractors, model choices

Also read `output-map-entry.md` from the same folder.

## 2. Inspect the real material

Look at:
- Existing outputs of this kind
- How their consumers actually use them
- What has gone wrong before (run records in `.runs/`, issues, user corrections)

Use `/weiver:ground` if this means a lot of reading.

## 3. Write the verifier

Create `.claude/skills/verify-<name>/` at project scope, unless the user wants it personal:

```
verify-<name>/
  SKILL.md                 # the procedure
  output-map/README.md     # index: component | consumer | status | last verified
  output-map/<component>.md
  checks/                  # scripts for everything mechanical
```

`SKILL.md` needs:
- Frontmatter with `name: verify-<name>` and a description naming the outputs it covers. Leave it model-invocable so the verifier agent can load it.
- Five sections, in order:
  1. **Launch/Open**: how to get the output into its usable form, from a clean state
  2. **Health check**: it opens or starts without errors; record versions and config
  3. **Drive**: consume each output-map entry as its user would, running the template's check IDs
  4. **Capture evidence**: file names by check ID, in the evidence directory given
  5. **Clean up**: remove only what this run created

For `checks/`:
- Copy the relevant shared scripts from `${CLAUDE_PLUGIN_ROOT}/skills/route/scripts/` (`decision_matrix.py`, `eval_harness.py`).
- Write project-specific scripts for recalculations, schema checks, renders, and link checks.
- Prefer a script to a prose instruction whenever the check is mechanical.

## 4. Dry run

1. Spawn `weiver:verifier` to run `verify-<name>` end to end on a real, current output.
2. Where the run failed because of the verifier (wrong path, missing step, broken script), fix the verifier. Never change the output to make the verifier pass.
3. Mark a map entry `Proven <date>` only if the dry run actually exercised it. Everything else stays `Unproven`.

## 5. Report

- What's covered and what isn't
- What the user must supply: credentials, sample data, human labels, thresholds
- Suggest a scheduled `/weiver:maintain-verifier <name>`: weekly by default, daily for active projects
