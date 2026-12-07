#!/usr/bin/env python3
"""Run records for verified work.

  runs.py init <slug> [--root .runs]      create .runs/<date>-<slug>/ and print its path
  runs.py log <run> <phase> <decision> <reason> <evidence> <result>
                                          append one row to decision-log.tsv
  runs.py check <run>                     validate frame.md and report.md; exit 1 on problems
  runs.py export <run> <out.md>           write a shareable report.md copy without evidence or paths

report.md must contain a verdict table with this header:
  | ID | Criterion | Verdict | Evidence | Note |
Verdicts: PASS, FAIL, UNVERIFIED, JUDGED.
"""
import argparse
import datetime as dt
import os
import re
import sys

LOG_HEADER = ["time", "phase", "decision", "reason", "evidence", "result"]
VERDICTS = {"PASS", "FAIL", "UNVERIFIED", "JUDGED"}


def slugify(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "run"


def clean(field):
    return re.sub(r"[\t\r\n]+", " ", str(field)).strip()


def cmd_init(args):
    name = f"{dt.date.today().isoformat()}-{slugify(args.slug)}"
    path = os.path.join(args.root, name)
    n = 2
    while os.path.exists(path):
        path = os.path.join(args.root, f"{name}-{n}")
        n += 1
    try:
        os.makedirs(os.path.join(path, "evidence"))
        with open(os.path.join(path, "decision-log.tsv"), "w", encoding="utf-8") as f:
            f.write("\t".join(LOG_HEADER) + "\n")
    except OSError as e:
        print(f"error: cannot create {path}: {e.strerror}; pass --root <writable dir>", file=sys.stderr)
        return 1
    print(os.path.abspath(path))
    return 0


def cmd_log(args):
    log = os.path.join(args.run, "decision-log.tsv")
    if not os.path.exists(log):
        print(f"error: {log} not found; run init first", file=sys.stderr)
        return 1
    now = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    row = [now, args.phase, args.decision, args.reason, args.evidence, args.result]
    with open(log, "a", encoding="utf-8") as f:
        f.write("\t".join(clean(x) for x in row) + "\n")
    print(f"logged: {args.phase} | {clean(args.decision)}")
    return 0


def parse_verdict_rows(text):
    rows, in_table = [], False
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.strip().startswith("|"):
            in_table = False
            continue
        low = [c.lower() for c in cells]
        if len(low) >= 5 and low[:5] == ["id", "criterion", "verdict", "evidence", "note"]:
            in_table = True
            continue
        if in_table and set(line.replace("|", "").strip()) <= set("-: "):
            continue
        if in_table and len(cells) >= 4:
            rows.append(cells)
    return rows


def evidence_paths(cell):
    found = re.findall(r"`([^`]+)`", cell)
    if not found:
        found = [p for p in re.split(r"[,;\s]+", cell) if "/" in p or "." in p]
    return [p for p in found if not p.startswith("http")]


def cmd_check(args):
    run, problems, warnings = args.run, [], []

    frame = os.path.join(run, "frame.md")
    if not os.path.exists(frame):
        problems.append("frame.md missing")
    else:
        text = open(frame, encoding="utf-8").read()
        m = re.search(r"^##\s*Done means\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not m:
            problems.append("frame.md has no '## Done means' section")
        elif not re.search(r"^\s*\d+[.)]\s+\S", m.group(1), re.M):
            problems.append("'## Done means' has no numbered criteria")

    report = os.path.join(run, "report.md")
    if not os.path.exists(report):
        problems.append("report.md missing")
        rows = []
    else:
        rows = parse_verdict_rows(open(report, encoding="utf-8").read())
        if not rows:
            problems.append("report.md has no verdict table "
                            "(| ID | Criterion | Verdict | Evidence | Note |)")

    counts = {v: 0 for v in VERDICTS}
    for cells in rows:
        rid, verdict = cells[0], cells[2].strip("* ").upper()
        evidence = cells[3] if len(cells) > 3 else ""
        note = cells[4] if len(cells) > 4 else ""
        if verdict not in VERDICTS:
            problems.append(f"{rid}: verdict '{cells[2]}' not in {sorted(VERDICTS)}")
            continue
        counts[verdict] += 1
        if verdict in {"PASS", "FAIL", "JUDGED"}:
            paths = evidence_paths(evidence)
            if not paths:
                problems.append(f"{rid}: {verdict} without an evidence file")
            for p in paths:
                full = p if os.path.isabs(p) else os.path.join(run, p)
                if not os.path.exists(full):
                    problems.append(f"{rid}: evidence not found: {p}")
        if verdict == "UNVERIFIED" and not (note or evidence).strip():
            problems.append(f"{rid}: UNVERIFIED without a reason")

    if os.path.exists(os.path.join(run, "decision-log.tsv")):
        n = sum(1 for _ in open(os.path.join(run, "decision-log.tsv"), encoding="utf-8")) - 1
        if n == 0:
            warnings.append("decision-log.tsv has no entries")

    summary = ", ".join(f"{k}={counts[k]}" for k in ["PASS", "FAIL", "UNVERIFIED", "JUDGED"])
    print(f"verdicts: {summary}")
    for w in warnings:
        print(f"warning: {w}")
    for p in problems:
        print(f"problem: {p}")
    if counts["FAIL"]:
        print("note: FAIL rows present; report them first, do not call the task done")
    if problems:
        print("check: FAILED")
        return 1
    print("check: OK")
    return 0


PATH_RE = r"(\.runs/|(?<![\w.:/])/[^\s/`()|]+/|[A-Za-z]:\\|~[/\\]|evidence/|swarm/|baseline/)"  # any absolute or run path
DROP_SECTION_RE = re.compile(r"^#{1,6}\s.*(/prove|verification of this report|independent verification)", re.I)


def strip_paths(line):
    """Remove backticked or bare run/evidence/absolute paths from one line."""
    tok = r"[^\s`()|]*(?:" + PATH_RE + r"[^\s`()|]*|\.(?:txt|png|log|jsonl))"
    line = re.sub(r"\s*\(\s*`?" + tok + r"`?\s*\)", "", line)  # whole "(path)" groups
    return re.sub(r"[ \t]*[,;]?[ \t]*`?" + tok + r"`?", "", line)


def cmd_export(args):
    """Write a shareable copy of report.md: drop Evidence columns, verification sections and paths."""
    src = os.path.join(args.run, "report.md")
    if not os.path.exists(src):
        print(f"error: {src} not found", file=sys.stderr)
        return 1
    out, ev, skip_level = [], None, None
    for line in open(src, encoding="utf-8").read().splitlines():
        h = re.match(r"^(#{1,6})\s", line)
        if h and skip_level is not None and len(h.group(1)) <= skip_level:
            skip_level = None
        if h and DROP_SECTION_RE.match(line):
            skip_level = len(h.group(1))
        if skip_level is not None:
            continue
        if line.lstrip().startswith("|"):
            cells = line.split("|")
            if any(c.strip().lower() == "evidence" for c in cells):
                ev = [c.strip().lower() for c in cells].index("evidence")
            if ev is not None and len(cells) > ev:
                del cells[ev]
            line = "|".join(cells)
        else:
            ev = None
        out.append(strip_paths(line))
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"
    left = [l for l in text.splitlines() if re.search(PATH_RE, l)]
    if left:
        for l in left[:10]:
            print(f"problem: path left: {l[:120]}")
        print("export: FAILED")
        return 1
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"export: OK -> {args.out}")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # avoid Windows cp1252 crashes
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("slug")
    p.add_argument("--root", default=".runs")
    p = sub.add_parser("log")
    for a in ["run", "phase", "decision", "reason", "evidence", "result"]:
        p.add_argument(a)
    p = sub.add_parser("check")
    p.add_argument("run")
    p = sub.add_parser("export")
    p.add_argument("run")
    p.add_argument("out")
    args = ap.parse_args()
    return {"init": cmd_init, "log": cmd_log, "check": cmd_check, "export": cmd_export}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
