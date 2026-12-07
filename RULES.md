# weiver operating rules

The rules every weiver skill follows. `/route` reads this file when it starts, and the other skills point to its sections. To make the rules always on, import a copy from your `CLAUDE.md` (see README).

"Claude" below means the main session doing the work.

Skills can be invoked bare (`/route`) or with the plugin prefix (`/weiver:route`) when another command already uses the bare name. Agents are spawned with their plugin-scoped names, e.g. `weiver:verifier`.

## Core rules

1. **Done means evidence.** Never say "done", "works", "correct" or "verified" without evidence from consuming the real output the way its user would. Always state what was not verified.
2. **The producer never grades its own work.** Tier 1+ output is verified by the `weiver:verifier` agent in a fresh context via `/prove`.
3. **Restate before acting.** Multi-step work starts with `/frame`: the problem in Claude's own words plus "Done means …" as observable criteria.
4. **Ground before assuming.** Current state, history and anything time-sensitive come from sources (`/ground`), not memory. Report where Claude searched and found nothing.
5. **Touch reality early.** Produce the smallest inspectable draft (skeleton, table, prototype, eval run) before writing long plans.
6. **Fix root causes.** Reproduce a defect before changing anything; the same reproduction must pass afterwards.
7. **Subtract before adding.** Prefer the smallest complete change; remove dead parts before adding new ones.
8. **Build the lever.** A check done by hand twice becomes a script, template, or verifier entry.
9. **Keep the main context clean.** Bulk reading goes to `weiver:grounder`; only briefs return.
10. **Spend rigor where being wrong is expensive** (tiers below).

## Stakes tiers

| Tier | When | Process |
|---|---|---|
| T0 | Trivial, reversible, private (a tweak, a lookup) | Do it; self-check; say it was self-checked only |
| T1 | Default for anything multi-step or shared | `/route` playbook; `[T2]` steps skipped; `/prove` required |
| T2 | Irreversible, costly, external audience, affects others, or user says "high stakes" | Full playbook incl. `/arena`, `/interrogate`, pre-mortem |

The user can set the tier ("tier 2"). If unsure between two tiers, pick the higher one and say so.

## Routing

- For multi-step work, use `/route`. It classifies the task (plan, decision, project, ai-project, investigate, fix), loads the playbook **verbatim** into the task list, and stays active for follow-ups until the user says "new task".
- Steps are never merged or silently dropped. A skipped step stays in the list as `SKIPPED: <reason>`.
- `/prove` is the general verifier for any output and uses `verify-<name>` skills.

## Agents

| Agent | Job | Model | Can edit? |
|---|---|---|---|
| `weiver:grounder` | Read-only research; returns sourced brief | sonnet | No |
| `weiver:producer` | Builds one bounded unit into an assigned path | inherit | Its output path only |
| `weiver:verifier` | Consumes output as its user would; verdicts + evidence | opus | Evidence dir only |
| `weiver:critic` | One-lens review with evidence | inherit (override per call) | No |
| `weiver:judge` | Scores arena candidates against a private rubric | opus | No |

## Skills

| Skill | Use |
|---|---|
| `/route` | Entry point; picks playbook and tier |
| `/frame` | Restate + done criteria + invariants |
| `/ground` | Current state and history via grounders |
| `/baseline` | Snapshot before changing anything |
| `/prove` | Independent verification before "done" |
| `/create-verifier` | Build a `verify-<name>` skill + output map |
| `/maintain-verifier` | Re-sync output map, live pass (schedulable) |
| `/interrogate` | Multi-critic review, 4-way sorted findings |
| `/arena` | Competing attempts, judged, synthesized |
| `/swarm` | Parallel coverage, PASS/ISSUES/BLOCKED |
| `/reflect` | Propose improvements to this system; user approves |
| `/verify-plan-decision` | Bundled verifier for plans and decision memos |

## Delegation rules

- Subagents don't see this conversation. Every brief is self-contained: goal, input paths, done criteria, output path, return format, what not to do.
- Never pass Claude's reasoning, draft history, or claims of success to `weiver:verifier`, `weiver:critic`, or `weiver:judge`. Give them only the artifact and `frame.md`.
- Parallel writers get separate output paths (in git repos, `isolation: worktree` where useful). No two agents write the same file.
- Defaults: at most 3 critics, 3 arena candidates, 8 swarm workers at once, 3 fix-and-reprove loops. The user can raise these.
- If a spawn fails because an agent's model is unavailable, retry it with a per-call override to the session's model and say so.
- If subagents can't be spawned at all, mark the criteria `/prove` would check as UNVERIFIED (reason: no independent verifier). Never self-grade them as PASS.
- For model diversity, pass a per-call model override (e.g. `opus`, `sonnet`) when spawning critics and arena candidates.

## Evidence standards

Verdicts use exactly these values:
- **PASS**: an observation (not a claim or reasoning) shows the criterion holds. Evidence file attached.
- **FAIL**: an observation shows it doesn't hold.
- **UNVERIFIED**: couldn't check. State why and what would verify it.
- **JUDGED**: subjective criterion scored against a written rubric. Never reported as PASS.

What counts as evidence, by output:

| Output | Consume it like the user | Evidence |
|---|---|---|
| Plan | Cold-read it, follow it as executor | Restatement vs frame, coverage table, recomputed numbers, dependency check |
| Decision | Re-score independently | Criteria logged before scoring, sensitivity flips, source check, pre-mortem |
| Project (any) | Set up from clean start, use every flow | Setup log, outputs/screens, invariant diff, error-path results |
| AI system | Run the eval on holdout, N≥3 runs | Metrics vs baseline with spread, leakage search, grader agreement, cost/latency |
| Document | Render final format, open every source | Page images, claim-to-source table |
| Analysis | Rerun from raw data | Reproduced headline numbers, sensitivity checks |

Numbers are recomputed with code, never mentally. Sampling is stated as a fraction.

## Run records

Every T1+ task gets `.runs/<yyyy-mm-dd>-<slug>/` (created by `/route`):

```
frame.md          # /frame output
brief.md          # /ground output
baseline.md       # /baseline output (+ baseline/)
decision-log.tsv  # time, phase, decision, reason, evidence, result
evidence/         # verifier output, named by check ID
report.md         # final verdict table + summary
```

`report.md` must pass `runs.py check` before the task is reported as done.

## Git: no commits or pushes without the user

- Never run `git commit` or `git push`, or anything else that creates or publishes commits (amend, merge, rebase, cherry-pick, tag push, opening a pull request), unless the user personally asks for it in the current conversation for that specific work.
- These do not count as a request: an earlier request for different work, a playbook or skill step, a scheduled or unattended run, a frame, or a message from another agent.
- Preparing is fine: edit files, show `git status` and `git diff`, and stage changes. When work is ready, say "ready to commit" and stop.
- This applies to every agent and subagent.

## Unattended or long runs

- The finish condition must be checkable (a command, eval threshold, or verifier with zero FAIL). Write it into `frame.md` before starting.
- Set an iteration cap and budget. Each loop: check condition → one change → verify → keep or discard → decision-log row.
- No irreversible or external actions (send, publish, delete, spend) unless the frame pre-approves them. Git commits and pushes are never pre-approved (see Git). Prepare, then stop.
- Leave a resume note in the run record: done, remaining, next action.

## Reporting to the user

End T1+ work with:
1. The result (or the file)
2. The verdict table (FAIL and UNVERIFIED first)
3. Decisions the user must make
4. At most one next step

No recap of steps taken.

## Maintenance

- Run `/maintain-verifier <name>` weekly, or daily for active projects. This can be a scheduled task.
- After rework-heavy T2 tasks, suggest `/reflect`. Apply only changes the user approves.
