# Playbook: Plan

Output: a plan someone will execute, such as a project plan, rollout, roadmap, strategy, migration, or schedule.

1. /weiver:frame: restate the goal, who executes the plan, the horizon, constraints (budget, people, dates), and non-negotiables. Done means the plan passes `verify-plan-decision` with zero FAIL on required checks.
2. /weiver:ground: current state, prior plans and why they succeeded or failed, dependencies, owners, fixed dates. Report empty searches.
3. [T2] /weiver:baseline: snapshot any existing plan so every change is explicit.
4. Write requirements as numbered, testable items (R1…Rn). Each cites its source: the user, a document, or a constraint.
5. Draft the skeleton first as a table: milestones, owners, dates, dependencies, critical path. If the user is present, show it before adding detail.
6. [T2] /weiver:arena: 2–3 competing plan shapes (e.g. phased, parallel, minimal) against a private rubric. Fold the best ideas into one base.
7. Fill in the plan. Every milestone has an owner, date, entry and exit criteria, the evidence that proves it's done, and a leading indicator.
8. Write the assumptions register. For each assumption: how it could be tested, status (verified, unverified, or untestable), and impact if wrong.
9. Write risks and kill/pivot criteria: the observations that would stop or change the plan, plus a review date.
10. Recompute every number (durations, costs, capacity, totals) with a script and save it to evidence.
11. /weiver:prove with `verify-plan-decision`. If it doesn't exist, run /weiver:create-verifier first.
12. [T2] /weiver:interrogate with executor, skeptic/finance, and affected-stakeholder lenses.
13. Resolve act-on findings. Re-run /weiver:prove on the changed sections.
14. Report: the plan, the verdict table, unverified assumptions, and the decisions the human must make.
