---
name: reflect
description: After a difficult, reworked, or failed task, review what happened and propose concrete improvements to skills, playbooks, verifiers, agents, or the rules file. Proposals only; nothing changes without user approval. Use when the user types /reflect, or offer it at the end of a tier 2 task that needed rework.
---

1. **Collect the record:**
   - `frame.md`
   - The decision log
   - The verdict tables, including earlier failed rounds
   - Fix-and-reprove loops
   - User corrections in this conversation
2. **Review.** Spawn 2 `weiver:critic` agents with different per-call models. Give them the record and the relevant skill, agent, and verifier files. Lens: "What instruction, check, script, or tool would have prevented each problem?"
3. **Synthesize proposals.** For each proposal, give:
   - The file
   - The exact change (diff-style)
   - The problem it prevents
   - Evidence from this run
4. **Sort:**
   - **Accept**: a recurring or costly problem fixed by a small change
   - **Backlog**: needs more evidence (seen once, unclear cause)
   - **Reject**: a one-off that would over-fit the system
5. **Present.** Apply only the Accept items the user approves.

Prefer a check or script (a lever) over more prose. Remove instructions that no longer earn their place. Keep the rules file under 200 lines.

Installed plugin files are replaced on every plugin update. A change to a weiver skill, agent, playbook, or `RULES.md` should be proposed as an issue or pull request to the weiver repo, or applied to the user's own fork. Changes to project verifiers (`.claude/skills/verify-<name>/`) and the user's `CLAUDE.md` can be applied locally.
