---
name: swarm
description: Split coverage work into independent slices and run one worker per slice in parallel, each returning PASS / ISSUES / BLOCKED with evidence, merged into one report. Use for checking or producing many similar items the same way (every section, source, case category, file, or region). For competing designs of one thing, use /arena instead.
argument-hint: "[what to cover] [slice rule]"
---

1. **Slice.** Define slices so that no two workers write the same file. State the slice rule and list the slices.
2. **Brief template.** Write one brief template containing the task or check, the slice, the output path (`<run>/swarm/<slice>/`), and the return format.
3. **Spawn.** Launch the workers in parallel, at most 8 at once unless the user raises the limit:
   - `weiver:verifier` for checks
   - `weiver:producer` for production slices
   - `weiver:grounder` for research slices
4. **Return format.** Each worker returns one line: `SLICE | PASS / ISSUES / BLOCKED | summary | evidence path`.
5. **Merge.** Combine the lines into one table: ISSUES first, then BLOCKED with what each needs, then PASS.
6. **Check coverage.** Count the slices returned against the slices planned. Any missing slice is reported as BLOCKED.
7. **Leftovers.** Put `--rm --label run=<run-slug>` and a `timeout` in every brief that starts containers. After merging, `docker ps --filter label=run=<run-slug>` and `pgrep -af <run-dir>` must be empty; stop anything listed and log it.
