---
name: maintain-verifier
description: Re-sync a verify-<name> skill and its output map with the current state of the outputs it covers, then run one live verification pass. Use on a schedule (weekly, or daily for active projects), after large changes, or when /prove reports verifier errors.
argument-hint: "[verifier name]"
---

## 1. Load
If the verifier lives inside the weiver plugin (for example `verify-plan-decision`), first copy its folder to `.claude/skills/verify-<name>/` in the project and maintain the copy. Plugin files are replaced on every update.

Read `verify-<name>/SKILL.md`, `output-map/`, and `checks/`.

## 2. Diff the map against reality
For each map entry, check that:
- The component still exists
- The consumer still reaches it the same way
- The proof state still applies

Then look for components with no entry: new sections, commands, flows, outputs, eval categories, or guardrails.

## 3. Update the verifier
Update map entries, steps, and check scripts to match how things are now reached and inspected. Add entries for new components, marked `Unproven`.

## 4. Live pass
Spawn `weiver:verifier` to run the full `verify-<name>` on the current outputs, with evidence going to `.runs/<date>-maintain-<name>/evidence/`.

## 5. Classify every failure
- **Verifier defect** (wrong path, outdated step, broken script): fix the verifier.
- **Output defect** (the thing itself is wrong): report it.

Never edit the map or the checks to make an output defect pass.

## 6. Update status
Set `Proven <date>` only on entries this pass exercised. Set `Failing since <date>` on output defects.

## 7. Report
- Changes made to the verifier
- Output defects found
- Entries still unproven
- What's needed from the user

If the user wants this recurring, offer a scheduled task with the prompt `/weiver:maintain-verifier <name>`.
