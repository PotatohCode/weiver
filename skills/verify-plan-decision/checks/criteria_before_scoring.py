"""Check a run's decision-log.tsv shows criteria/weights logged no later than any scoring row."""
import csv, sys

if len(sys.argv) != 2 or sys.argv[1] in ('-h', '--help'):
    print('usage: criteria_before_scoring.py <decision-log.tsv>')
    sys.exit(0 if len(sys.argv) == 2 else 2)
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t'))
crit = [r['time'] for r in rows if r['phase'] == 'criteria']
score = [r['time'] for r in rows if r['phase'] in ('score', 'scoring')]
print('criteria rows:', crit)
print('scoring rows :', score)
ok = bool(crit) and all(min(crit) <= s for s in score)
print('PASS' if ok else 'FAIL')  # verdict for PD7 timestamp part
sys.exit(0 if ok else 1)
