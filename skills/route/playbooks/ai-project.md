# Playbook: AI project

Output: an AI system or component, such as a prompt, agent, RAG pipeline, classifier, extractor, model choice, fine-tune, or AI feature.

1. /weiver:frame: the task the AI performs, its user, the cost of each failure type (which errors are worst), and constraints (latency, cost per run, privacy). Done means eval results meet the step-3 thresholds on holdout, with no regression beyond spread on the baseline.
2. /weiver:ground: the current system, prior experiments and results, available data, and known failure reports.
3. Define the eval before building:
   - Golden set in JSONL with ids and categories. Start with at least 30 cases covering typical, edge, adversarial, and known past failures.
   - Graders: deterministic first (exact, contains, regex, numeric tolerance, schema). Use an LLM judge only for what code can't check, and give it a written rubric.
   - Thresholds per metric, logged now, before any results.
   - A dev/holdout split. Tune on dev; report on holdout only.
4. /weiver:baseline: run the current system, or the simplest viable baseline (plain prompt, majority class, existing tool), through the route skill's `scripts/eval_harness.py` with `--save-baseline`. Save the results.
5. If `verify-<project>` doesn't exist, run /weiver:create-verifier with the ai-project template.
6. [T2] Validate the LLM graders: score at least 15 cases by hand (or ask the user to) and compare. If agreement is below 80%, fix the rubric before trusting the grader.
7. [T2] /weiver:arena: competing approaches (prompt variants, retrieval strategies, models), all scored by the same eval.
8. Hill-climb: one hypothesis per change → eval on dev → keep only if the gain exceeds run-to-run spread, otherwise discard → decision-log row every time.
9. Run each final candidate at least 3 times. Report mean and spread. A gain smaller than the spread is not a gain.
10. /weiver:prove: the verifier runs the holdout eval from a clean start and checks leakage, cost and latency, and adversarial cases.
11. [T2] /weiver:interrogate with evaluator/statistician, adversarial-user, and safety/privacy lenses.
12. Report: a metric table vs baseline with spread, a failure taxonomy of remaining errors, known limits, and cost/latency.
