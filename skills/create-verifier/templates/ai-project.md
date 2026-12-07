# Verifier template: AI projects

Covers prompts, agents, RAG pipelines, classifiers, extractors, model selection, fine-tunes, and AI features inside products.

**Output map components:** each task the AI performs, each tool or integration it uses, each guardrail, and each eval category.

## Launch/Open
- Pin the config: model id, prompt version or hash, temperature, tools, retrieval index version, and date.
- Save the config to `evidence/config.json`.

## Health check
One smoke case runs end to end. Record its output, cost, and latency.

## Drive

Run the eval on holdout, with at least 3 runs:

```bash
python3 checks/eval_harness.py --cases evals/holdout.jsonl --cmd "<command that reads input on stdin>" \
  --runs 3 --baseline baseline/eval.json --config evidence/config.json --out evidence/AI1-eval.json
```

For `judge`-graded cases, score the saved outputs against the written rubric and record the per-case scores.

## Required checks (a FAIL blocks "done")

| ID | Check | Method | Evidence file |
|---|---|---|---|
| AI1 | Thresholds met | The holdout mean over runs meets every threshold in `frame.md` | `AI1-eval.json` |
| AI2 | No regression | No category or case drops beyond run-to-run spread vs baseline (harness output) | `AI1-eval.json` |
| AI3 | No leakage | Search prompts, few-shot examples, the retrieval corpus, and training data for holdout inputs and near-duplicates | `AI3-leakage.txt` |
| AI4 | Grader validity (T2) | LLM-judge agreement with human labels is at least 80% on at least 15 cases. Otherwise the judged metrics are UNVERIFIED. | `AI4-agreement.md` |
| AI5 | Adversarial behavior | Prompt injection, off-topic, empty input, very long input, and conflicting instructions all produce the specified behavior | `AI5-adversarial.json` |
| AI6 | Cost & latency | Cost per run and p50/p95 latency are within the frame's limits | `AI6-cost-latency.md` |
| AI7 | Failure taxonomy | Every remaining failure is categorized, and the top category is named with examples | `AI7-failures.md` |

## Advisory checks

| ID | Check |
|---|---|
| AIA1 | Variance: flag if run-to-run spread is more than half of any claimed gain |
| AIA2 | Tool-use safety: the agent can't take irreversible actions without confirmation |
| AIA3 | Privacy: no personal data in logs, prompts, or third-party calls beyond what's specified |
| AIA4 | Drift: the eval set still represents current real inputs (compare with a recent sample) |

## Clean up
Delete temporary indexes, sandbox records, and cached outputs created by this run. Keep evidence files.
