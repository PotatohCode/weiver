#!/usr/bin/env python3
"""Run an AI system over eval cases N times, grade deterministically, compare to a baseline.

Cases (JSONL), one per line:
  {"id": "c1", "category": "typical", "input": "...", "grader": "contains", "expected": "Paris"}
Graders:
  exact     output.strip() == expected
  contains  expected (str or list of str, all required) appears in output, case-insensitive
  regex     re.search(expected, output) matches
  numeric   first number in output within "tolerance" (default 0) of expected
  json      output parses as JSON and has every key in expected (list of keys)
  judge     not graded here; output saved for a rubric/LLM judge (reported as ungraded)

The system under test is any shell command that reads the case input on stdin and
prints its answer on stdout, e.g.  --cmd "python3 my_agent.py"

Usage:
  eval_harness.py --cases evals/holdout.jsonl --cmd "python3 app.py" --runs 3 \
      --out evidence/eval.json [--baseline baseline/eval.json] [--save-baseline baseline/eval.json] \
      [--timeout 120] [--config config.json]

Output: per-case pass counts, pass rate mean and spread across runs, per-category rates,
latency p50/p95, regressions vs baseline beyond spread. Exit 0 always; read the report.
"""
import argparse
import json
import re
import statistics
import subprocess
import sys
import time


def grade(case, output):
    g = case.get("grader", "exact")
    exp = case.get("expected")
    if g == "exact":
        return output.strip() == str(exp).strip()
    if g == "contains":
        needles = exp if isinstance(exp, list) else [exp]
        return all(str(n).lower() in output.lower() for n in needles)
    if g == "regex":
        return re.search(exp, output, re.S) is not None
    if g == "numeric":
        m = re.search(r"-?\d+(?:\.\d+)?", output.replace(",", ""))
        return m is not None and abs(float(m.group()) - float(exp)) <= float(case.get("tolerance", 0))
    if g == "json":
        try:
            obj = json.loads(output)
        except (ValueError, TypeError):
            return False
        return isinstance(obj, dict) and all(k in obj for k in (exp or []))
    if g == "judge":
        return None
    raise SystemExit(f"error: unknown grader '{g}' in case {case.get('id')}")


def run_case(cmd, case, timeout):
    t0 = time.perf_counter()
    try:
        p = subprocess.run(cmd, shell=True, input=str(case["input"]), capture_output=True,
                           text=True, timeout=timeout)
        out, err, rc = p.stdout, p.stderr[-2000:], p.returncode
    except subprocess.TimeoutExpired:
        out, err, rc = "", "timeout", -1
    return out, err, rc, time.perf_counter() - t0


def pct(values, q):
    if not values:
        return None
    s = sorted(values)
    return s[min(len(s) - 1, int(round(q * (len(s) - 1))))]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # avoid Windows cp1252 crashes
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", required=True)
    ap.add_argument("--cmd", required=True)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--timeout", type=float, default=120)
    ap.add_argument("--out", required=True)
    ap.add_argument("--baseline")
    ap.add_argument("--save-baseline")
    ap.add_argument("--config", help="JSON file describing model/prompt/settings, copied into results")
    a = ap.parse_args()

    cases = [json.loads(l) for l in open(a.cases, encoding="utf-8") if l.strip()]
    ids = [c.get("id") for c in cases]
    if None in ids or len(set(ids)) != len(ids):
        raise SystemExit("error: every case needs a unique 'id'")

    per_case = {c["id"]: {"category": c.get("category", "uncategorized"), "passes": 0,
                          "graded_runs": 0, "outputs": [], "errors": []} for c in cases}
    run_rates, latencies = [], []
    for r in range(a.runs):
        passed = graded = 0
        for c in cases:
            out, err, rc, secs = run_case(a.cmd, c, a.timeout)
            latencies.append(secs)
            res = grade(c, out) if rc == 0 else False
            pc = per_case[c["id"]]
            pc["outputs"].append(out[-4000:])
            if rc != 0:
                pc["errors"].append(f"run{r+1}: rc={rc} {err.strip()[:300]}")
            if res is not None:
                graded += 1
                pc["graded_runs"] += 1
                if res:
                    passed += 1
                    pc["passes"] += 1
        run_rates.append(passed / graded if graded else 0.0)

    cats = {}
    for cid, pc in per_case.items():
        if pc["graded_runs"]:
            d = cats.setdefault(pc["category"], [0, 0])
            d[0] += pc["passes"]
            d[1] += pc["graded_runs"]
    cat_rates = {k: v[0] / v[1] for k, v in cats.items()}

    mean = statistics.mean(run_rates)
    spread = (max(run_rates) - min(run_rates)) if len(run_rates) > 1 else 0.0
    result = {
        "cases_file": a.cases, "cmd": a.cmd, "runs": a.runs,
        "config": json.load(open(a.config, encoding="utf-8")) if a.config else None,
        "pass_rate_mean": mean, "pass_rate_runs": run_rates, "spread": spread,
        "category_rates": cat_rates,
        "latency_p50_s": pct(latencies, 0.5), "latency_p95_s": pct(latencies, 0.95),
        "ungraded_cases": [cid for cid, pc in per_case.items() if pc["graded_runs"] == 0],
        "cases": per_case,
    }

    regressions = []
    if a.baseline:
        b = json.load(open(a.baseline, encoding="utf-8"))
        tol = max(spread, b.get("spread", 0.0))
        result["baseline_pass_rate_mean"] = b["pass_rate_mean"]
        result["delta_vs_baseline"] = mean - b["pass_rate_mean"]
        for cat, rate in cat_rates.items():
            br = b.get("category_rates", {}).get(cat)
            if br is not None and rate < br - tol:
                regressions.append({"category": cat, "baseline": br, "now": rate})
        for cid, pc in per_case.items():
            bc = b.get("cases", {}).get(cid)
            if bc and bc["graded_runs"] and pc["graded_runs"]:
                if pc["passes"] / pc["graded_runs"] < bc["passes"] / bc["graded_runs"] - 0.5:
                    regressions.append({"case": cid, "baseline": bc["passes"] / bc["graded_runs"],
                                        "now": pc["passes"] / pc["graded_runs"]})
        result["regressions"] = regressions

    json.dump(result, open(a.out, "w", encoding="utf-8"), indent=2)
    if a.save_baseline:
        json.dump(result, open(a.save_baseline, "w", encoding="utf-8"), indent=2)

    print(f"cases={len(cases)} runs={a.runs}")
    print(f"pass rate mean={mean:.3f} runs={[round(x, 3) for x in run_rates]} spread={spread:.3f}")
    for cat, rate in sorted(cat_rates.items()):
        print(f"  {cat:<20} {rate:.3f}")
    print(f"latency p50={result['latency_p50_s']:.2f}s p95={result['latency_p95_s']:.2f}s")
    if result["ungraded_cases"]:
        print(f"ungraded (judge) cases: {len(result['ungraded_cases'])} - score with the rubric")
    errs = sum(len(pc["errors"]) for pc in per_case.values())
    if errs:
        print(f"command errors: {errs} (see 'errors' in {a.out})")
    if a.baseline:
        d = result["delta_vs_baseline"]
        verdict = "within spread" if abs(d) <= max(spread, 1e-9) else ("gain" if d > 0 else "loss")
        print(f"vs baseline: {result['baseline_pass_rate_mean']:.3f} -> {mean:.3f} "
              f"(delta {d:+.3f}, {verdict})")
        print(f"regressions: {len(regressions)}")
        for r in regressions:
            print(f"  {r}")
    print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
