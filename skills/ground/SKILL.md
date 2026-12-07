---
name: ground
description: Gather current state (how it works now) and history (why it is this way) from sources before planning, deciding, building, or fixing. Delegates reading to grounder subagents and returns a compact sourced brief. Use when work depends on existing material, prior decisions, or time-sensitive facts.
argument-hint: "[topic or question]"
---

1. Split the topic into 1–4 independent slices. Use one slice for narrow questions. Typical slices:
   - **Mechanics**: how it works now (files, systems, current plan or process)
   - **History**: why it's this way (prior decisions, run records in `.runs/`, git history, tickets, meeting notes)
   - **Constraints and data**: budgets, owners, dates, datasets, policies
   - **External facts**: web sources for anything current (prices, rules, versions, market facts)
2. Spawn one `weiver:grounder` per slice, in parallel. Each brief is self-contained: the question, the slice, where to look (paths, URLs, connectors), and the return format from the grounder's instructions.
3. Merge the results into `brief.md` in the run directory:
   - `## Facts`, each with a source
   - `## Inferences`, each with its basis
   - `## Searched, not found`
   - `## Contradictions`
   - `## Open questions`, only those that change the work
4. Keep only the brief in the main context. Don't paste raw findings.

## Rules

- Anything that can change over time (prices, rules, owners, versions, availability) needs a dated source. Otherwise mark it unverified.
- An empty search is a result. Report it.
- If slices contradict each other, don't resolve the conflict by guessing. List it under Contradictions.
