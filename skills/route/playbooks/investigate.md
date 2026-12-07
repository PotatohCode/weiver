# Playbook: Investigate

Read-only. Output: an explanation backed by sources. Nothing gets changed.

1. /weiver:frame: the question, why it's being asked, and what form of answer is useful.
2. /weiver:ground: mechanics (how it works now) and history (why it's this way). For large topics, use parallel slices.
3. Separate facts (with sources) from inferences (with their basis). Report where evidence was searched for and not found.
4. Any script that drives an API (load, stress, replay, probe) first sends one canary request; save its response as evidence that the target code path ran. A headline number without a canary is UNVERIFIED.
5. Write the answer in this order: the direct answer, then the model of the system, then the sharp edges.
6. [T2] /weiver:interrogate the explanation against the sources, with accuracy and missing-alternatives lenses.
7. /weiver:prove the report after any /weiver:interrogate edits. Re-prove every criterion whose rows changed.
8. Report. Offer the natural follow-up (plan, fix, or decision) as a new task.
