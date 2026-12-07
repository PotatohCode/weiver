# Playbook: Decision

Output: a recommendation memo for a choice among options.

1. /weiver:frame: the decision in one sentence, the decider, the deadline, reversibility (one-way or two-way door), and what a good outcome looks like in measurable terms.
2. /weiver:ground: facts for each option, prior similar decisions and their outcomes, constraints. Keep facts and inferences separate.
3. Generate options: at least 2 real options plus "do nothing / defer". Remove an option only with a stated reason, logged.
4. Fix the criteria and weights before scoring any option. Log them in the decision log with phase `criteria`.
5. Build the evidence table (option × criterion). Each cell has a source or reads "estimate (basis)", with low/high for estimates.
6. Score with the route skill's `scripts/decision_matrix.py` and log the scoring with phase `score`. Run sensitivity: which single weight or estimate change flips the ranking, and by how much.
7. [T2] /weiver:arena: independent recommenders get the same brief and no view of each other. The judge compares reasoning, not votes.
8. Pre-mortem: assume the chosen option failed at the review date. List the top causes, then add mitigations or change the choice.
9. Write the recommendation: the choice, why, what would change the answer, leading indicators, review date, and reversal cost.
10. /weiver:prove with `verify-plan-decision`. If it doesn't exist, run /weiver:create-verifier first.
11. [T2] /weiver:interrogate with a devil's advocate for the runner-up, a risk/reversibility lens, and an evidence auditor.
12. Report: the memo and verdict table. State what the human is deciding. Never present the choice as certain.
