# Playbook: Project

Output: a working deliverable people use. Examples: an app, CLI, automation, data pipeline, spreadsheet model, document set, template system, SOP, or course.

1. /weiver:frame: the user, their job to be done, acceptance criteria as observable behaviors, and invariants (what must not change).
2. /weiver:ground: the existing system or materials, how they work now (mechanics), and why they have this shape (history).
3. /weiver:baseline: record current behavior and outputs for everything that will change, captured by running or opening the real thing.
4. Check for this project's verifier (`verify-<project>`). If there is none, run /weiver:create-verifier with the project template before building.
5. Sketch from the consumer's side: how the user reaches and uses each piece (commands, screens, files, sections, API calls). Design interfaces before internals.
6. [T2] /weiver:arena on the sketch when more than one credible shape exists.
7. Break the work into verifiable units. Each unit ends in a state the verifier can check. Add the units to the task list.
8. For each unit: build it, /weiver:prove the unit, fix root causes, then move on. Independent units can run via /weiver:swarm with separate output paths.
9. If the build keeps needing workarounds the sketch didn't anticipate (special cases, manual steps, casts, duplicated logic), stop. Revise the sketch and log why.
10. Full /weiver:prove: walk every acceptance criterion end to end, as the user would, from a clean start. Load, stress and e2e scripts first send one canary request whose saved response shows the target code path ran.
11. [T2] /weiver:interrogate with first-time-user, maintainer, and failure/edge-case lenses.
12. Update the output map for new or changed components in the same change, not later.
13. Report: the deliverable, the verdict table, known limits, and the decisions the human must make.
