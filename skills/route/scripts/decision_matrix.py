#!/usr/bin/env python3
"""Weighted decision scoring with sensitivity analysis.

Input JSON:
{
  "weights": {"cost": 3, "risk": 2, "speed": 1},          # any positive numbers
  "options": {
    "A": {"cost": 4, "risk": 3, "speed": 5},              # scores, higher = better
    "B": {"cost": 3, "risk": 5, "speed": 2}
  },
  "ranges": {"A.cost": [3, 5]}                            # optional low/high for estimates
}

Output: weighted totals, ranking, and every single change that flips the winner:
  - each weight scaled by (1 - p) and (1 + p)            (default p = 0.2)
  - each ranged estimate set to its low and high value
  - the smallest weight multiplier (0.1-3.0) that flips the winner, per criterion

Usage: decision_matrix.py input.json [--pct 0.2] [--json out.json]
"""
import argparse
import json
import sys


def totals(weights, options):
    wsum = sum(weights.values())
    out = {}
    for name, scores in options.items():
        missing = [c for c in weights if c not in scores]
        if missing:
            raise SystemExit(f"error: option {name} missing scores for {missing}")
        out[name] = sum(weights[c] * scores[c] for c in weights) / wsum
    return out


def winner(t):
    return max(t, key=lambda k: t[k])


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # avoid Windows cp1252 crashes
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--pct", type=float, default=0.2)
    ap.add_argument("--json", dest="json_out")
    a = ap.parse_args()

    data = json.load(open(a.input, encoding="utf-8"))
    weights, options = data["weights"], data["options"]
    if any(w <= 0 for w in weights.values()):
        raise SystemExit("error: weights must be positive")
    if len(options) < 2:
        raise SystemExit("error: need at least 2 options")

    base = totals(weights, options)
    top = winner(base)
    ranking = sorted(base, key=lambda k: -base[k])
    margin = base[ranking[0]] - base[ranking[1]]

    flips = []
    for c in weights:
        for f in (1 - a.pct, 1 + a.pct):
            w2 = dict(weights, **{c: weights[c] * f})
            w = winner(totals(w2, options))
            if w != top:
                flips.append({"change": f"weight {c} x{f:.2f}", "new_winner": w})

    for key, (lo, hi) in data.get("ranges", {}).items():
        opt, crit = key.split(".", 1)
        for val in (lo, hi):
            o2 = json.loads(json.dumps(options))
            o2[opt][crit] = val
            w = winner(totals(weights, o2))
            if w != top:
                flips.append({"change": f"{key} = {val}", "new_winner": w})

    breakpoints = {}
    for c in weights:
        m = 0.1
        found = None
        while m <= 3.0 + 1e-9:
            w = winner(totals(dict(weights, **{c: weights[c] * m}), options))
            if w != top and (found is None or abs(m - 1) < abs(found - 1)):
                found = round(m, 2)
            m += 0.05
        breakpoints[c] = found

    print("Weighted totals (weight-normalized):")
    for k in ranking:
        print(f"  {k:<20} {base[k]:.3f}")
    print(f"Winner: {top}  (margin over {ranking[1]}: {margin:.3f})")
    print(f"\nSingle changes that flip the winner (weights ±{int(a.pct*100)}%, estimate ranges):")
    if flips:
        for fl in flips:
            print(f"  {fl['change']:<30} -> {fl['new_winner']}")
    else:
        print("  none: ranking is robust to these changes")
    print("\nNearest weight multiplier that flips the winner (searched 0.1-3.0):")
    for c, m in breakpoints.items():
        print(f"  {c:<20} {'x'+str(m) if m else 'no flip in range'}")

    if a.json_out:
        json.dump({"totals": base, "ranking": ranking, "winner": top, "margin": margin,
                   "flips": flips, "breakpoints": breakpoints}, open(a.json_out, "w", encoding="utf-8"), indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
