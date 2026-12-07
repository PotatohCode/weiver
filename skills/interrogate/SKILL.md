---
name: interrogate
description: Multi-reviewer critique of a finished output (plan, decision memo, project, AI system, document). Sends the same artifact and intent to several critic agents on different models and lenses, then merges findings into act on / consider / noted / dismissed. Never applies changes. Use for tier 2 work or when the user asks for a review.
argument-hint: "[artifact path] [focus]"
---

## 1. Inputs
Give critics the artifact and `frame.md` (intent and done criteria). Don't give them your reasoning or what you think is good about it.

## 2. Spawn critics
Spawn 3 `weiver:critic` agents in parallel, one lens each. Use per-call model overrides for diversity, e.g. `opus`, `sonnet`, and the session model.

Default lenses:

| Output | Lens 1 | Lens 2 | Lens 3 |
|---|---|---|---|
| Plan | Executor: "can I start Monday with this?" | Skeptic / finance | Affected stakeholder |
| Decision | Advocate for the runner-up option | Risk and reversibility | Evidence auditor |
| Project | First-time user | Maintainer | Failure and edge-case hunter |
| AI project | Evaluator / statistician | Adversarial user | Safety and privacy |
| Document | Target reader | Fact checker | Editor for ambiguity |

If the user named a focus, it replaces the lens that fits it least.

## 3. Merge
Deduplicate the findings and note how many critics raised each one. Sort them into four groups:
- **Act on**: evidence-backed defects that break a done criterion or an invariant
- **Consider**: plausible improvements with trade-offs
- **Noted**: true but low impact
- **Dismissed**: with the reason for each

A finding without evidence goes to Consider at most.

## 4. Present
Show all four groups. Show Dismissed in full so the user can overrule it. Apply nothing until the playbook step or the user says to.

Note: all critics are Claude models. For more independence, the user can add a non-Claude reviewer through an MCP tool, if one is connected.
