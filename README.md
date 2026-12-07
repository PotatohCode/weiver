# weiver

A Claude Code plugin for rigorous, independently verified work on any kind of output: plans, decisions, projects, AI systems, documents and analyses.

You type `/route <task>`. Claude sorts the task by type and stakes, loads a step-by-step playbook into its task list, keeps a run record, and doesn't call the work done until a separate verifier agent with a fresh context has checked it the way a real user would.

## Install

In Claude Code:

```
/plugin marketplace add PotatohCode/weiver
/plugin install weiver@weiver
```

Or from a shell:

```bash
claude plugin marketplace add PotatohCode/weiver
claude plugin install weiver@weiver
```

Then run `/reload-plugins`, or start a new session. To check that it worked, type `/weiver:` and confirm that the skills appear in the list.

**You need:**
- Claude Code with plugin support.
- Python 3 (standard library only) for the bundled scripts. Claude runs `python3`. On Windows it falls back to `python` or `py -3`.
- Access to the Opus and Sonnet models, which the verifier, judge and grounder agents use (see [Cost](#cost)).

## Updating

```
/plugin marketplace update weiver
```

Auto-update for third-party marketplaces is off by default. To turn it on, open `/plugin` and go to Marketplaces.

## Quick start

```
/route plan the migration of our nightly cron jobs to GitHub Actions
/route fix: the weekly revenue report double-counts refunds
/route should we buy or build our feature-flag service? tier 2
```

`/route` announces its classification, for example `Type: decision · Tier: 2 · Reason: …`, then works through the playbook. Each run gets a folder in your project:

```
.runs/<date>-<slug>/
  frame.md          the problem restated, and "done means …" criteria
  brief.md          sourced facts on how things are now, and why
  baseline.md       a snapshot taken before any change
  decision-log.tsv  every non-trivial decision, with its reason and evidence
  evidence/         the verifier's output, named by check ID
  report.md         the final verdict table
```

The folder is created in the directory where Claude is working. You may want to add `.runs/` to your project's `.gitignore`.

What a run does on your machine:
- Creates `.runs/` in the working directory.
- Runs the bundled Python scripts, so expect Bash permission prompts for `python3`.
- Spawns subagents (see [Cost](#cost)).
- Never commits or pushes to git unless you ask in that conversation.

## Stakes tiers

| Tier | When | What happens |
|---|---|---|
| T0 | Trivial, reversible, private | Claude does it and self-checks. No playbook. |
| T1 | The default for multi-step or shared work | Playbook without the `[T2]` steps; independent `/prove` required |
| T2 | Irreversible, costly, seen by others, or you say "high stakes" | Full playbook, including `/arena`, `/interrogate` and a pre-mortem |

Name a tier in your request (`tier 2`) to override the classification.

## Cost

Independent verification costs tokens. At T1, a run uses at least one fresh-context verifier on Opus, plus grounder agents on Sonnet. A project at T1 also proves each unit, and each failed proof can loop up to three times. T2 adds up to three arena candidates, a judge on Opus, and three critics. Expect a T2 run to use many times the tokens of a plain chat. To get a feel for it, start with a small task at T1.

Each agent's model is set in the `model:` line of its file in `agents/`. If your account can't use one of these models, Claude retries the spawn with your session's model. To change the default, fork the repo and edit that line.

## Skills

If another command already uses a bare name, use the prefixed form (`/weiver:route`).

Only the plan and decision verifier ships with the plugin. For any other kind of output, `/prove` works out one-off checks from the run's `frame.md`, and `/create-verifier` builds a permanent verifier for outputs you produce repeatedly.

| Skill | What it does |
|---|---|
| `/route` | Entry point. Classifies the task (plan, decision, project, ai-project, investigate, fix) and its tier, then runs the matching playbook |
| `/frame` | Restates the task and writes "done means …" as observable criteria |
| `/ground` | Gathers current state and history from sources, using grounder agents |
| `/baseline` | Snapshots current behavior or numbers before anything changes |
| `/prove` | Independent verification: the verifier agent returns PASS, FAIL, UNVERIFIED or JUDGED for each criterion, with evidence |
| `/create-verifier` | Builds a reusable `verify-<name>` skill, with an output map and check scripts, for outputs you produce repeatedly |
| `/maintain-verifier` | Re-syncs a verifier with reality and runs a live pass. Suited to a schedule |
| `/interrogate` | Several critics review the output, each through a different lens; findings are sorted into act on, consider, noted and dismissed |
| `/arena` | 2–3 competing attempts, scored by a judge against a private rubric, then combined into one result |
| `/swarm` | Parallel workers check or produce many similar items, each returning PASS, ISSUES or BLOCKED |
| `/reflect` | After a hard task, proposes improvements to the system. Nothing changes without your approval |
| `/verify-plan-decision` | Bundled verifier for plans, roadmaps and decision memos. `/prove` calls it; you rarely run it yourself |

## Agents

| Agent | Job | Model |
|---|---|---|
| `weiver:grounder` | Read-only research that returns a sourced brief | sonnet |
| `weiver:producer` | Builds one bounded unit of work into an assigned path | inherits |
| `weiver:verifier` | Uses the output as its real user would; returns verdicts with evidence | opus |
| `weiver:critic` | Read-only review through one lens | inherits |
| `weiver:judge` | Scores arena candidates against a rubric, blind to who made them | opus |

## Bundled scripts

These live in `skills/route/scripts/`. Each one takes `--help`.

- `runs.py`: creates, logs and checks run records (`init`, `log`, `check`, `export`)
- `decision_matrix.py`: weighted scoring, with a sensitivity analysis showing which changes flip the winner
- `eval_harness.py`: runs an AI system over JSONL test cases N times, grades the outputs, and compares the results to a baseline

## The rules

The skills follow [`RULES.md`](RULES.md): evidence standards, tiers, delegation rules, report format, and a strict rule against committing or pushing to git unless you ask. `/route` reads the file when it starts, and the other skills point to its sections.

Optional: to apply the rules in every session in every project, including outside `/route`, import a copy from your user memory file:

```bash
mkdir -p ~/.claude
curl -fsSL https://raw.githubusercontent.com/PotatohCode/weiver/main/RULES.md -o ~/.claude/weiver-rules.md
grep -qxF '@~/.claude/weiver-rules.md' ~/.claude/CLAUDE.md 2>/dev/null || echo '@~/.claude/weiver-rules.md' >> ~/.claude/CLAUDE.md
```

This changes how Claude behaves everywhere, not only in `/route` runs. The copy doesn't update with the plugin, so re-run the `curl` line after you update. To undo, delete that line from `~/.claude/CLAUDE.md`.

## Customizing

Plugin updates replace the installed files, so local edits to them are lost. To change a skill, fork this repo and install from your fork. Verifiers that `/create-verifier` builds go in your project's `.claude/skills/`, so updates never touch them. `/maintain-verifier` copies a bundled verifier into the project before changing it.

## Releasing (maintainers)

Installed copies update only when `version` in `.claude-plugin/plugin.json` changes. Bump it in every release, run `claude plugin validate . --strict`, then push.

## Credits

Adapted from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (poteto), a Cursor plugin released under the MIT license, and generalized from code to any kind of output.

## License

MIT. See [LICENSE](LICENSE).
