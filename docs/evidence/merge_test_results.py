"""Replace only rows owned by this runner, preserving manual/hosted results."""
import csv

FIELDS = ['test_id','ac_id','category','steps','expected','actual','result','date','evidence','fix']


def save_results(path, results):
    incoming = {row[0] for row in results}
    retained = []
    if path.exists():
        with path.open(encoding='utf-8', newline='') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != FIELDS:
                raise ValueError('Unexpected tests.csv schema; refusing to overwrite')
            for row in reader:
                if row['test_id'] in incoming:
                    if row['evidence'] != 'docs/evidence/browser/results.txt':
                        raise ValueError('Test ID collision with another evidence source')
                else:
                    retained.append([row[field] for field in FIELDS])
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        writer.writerows(results + retained)
