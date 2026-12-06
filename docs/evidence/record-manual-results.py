"""Record the student-supplied checklist, preserving automated evidence."""
import csv
from pathlib import Path

path = Path('docs/tests.csv')
with path.open(encoding='utf-8', newline='') as stream:
    reader = csv.DictReader(stream)
    fields = reader.fieldnames
    rows = [row for row in reader if not row['test_id'].startswith('M-')]
tasks = [
 ('AC-02','Find author university and school'),
 ('AC-01','Switch KK RU EN'),
 ('AC-03','Find six completed subjects'),
 ('AC-05','Understand both projects'),
 ('AC-04','Find hobbies and plans'),
 ('AC-07','Open email and GitHub links'),
 ('AC-08','Use navigation'),
 ('AC-08','Read privacy statement'),
 ('','Use Tab Shift+Tab Enter'),
 ('','Inspect at 200 percent zoom'),
 ('','Check Firefox as second browser'),
 ('','Evaluate portrait and overall usability'),
]
for number, (ac, task) in enumerate(tasks, 1):
    rows.append(dict(zip(fields, [f'M-{number:02}', ac, 'manual', task,
        'Task completes without usability or functional obstacles',
        'PASS reported by student from participant B-01; see session limitations',
        'PASS','2026-12-04','docs/evidence/manual-session-2026-12-04.md',''])))
with path.open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=fields)
    writer.writeheader();writer.writerows(rows)
