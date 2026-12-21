"""Run with Python 3 and openpyxl. Pass the published Table S1 xlsx as argv[1]."""
import csv
import hashlib
import sys
from pathlib import Path
import openpyxl

source = Path(sys.argv[1])
assert hashlib.sha256(source.read_bytes()).hexdigest() == (
    "fe14471b0200c8ac850fb8d7e25cf725809dd3127ada87276fed44281e718bfb")
header, *rows = openpyxl.load_workbook(source, read_only=True).active.values
assert len(rows) == len({r[0] for r in rows}) == 16555
names = ["Control", "CR463.4", "CR464.2"]
with Path(__file__).with_suffix(".csv").open("w", newline="") as out:
    write = csv.writer(out, lineterminator="\n").writerow
    write(["early_pattern", "population", "series", "genes", "at_baseline",
           "missing_final", "min_pct", "max_pct"])
    for change in (True, False):
        label = "Changed" if change else "Stable"
        matched = [r[4:] for r in rows if r[4] and r[5]
                   and r[4] == r[7] == r[10] and r[5] == r[8] == r[11]
                   and (r[4] != r[5]) == change]
        complete = [r for r in matched if all(r)]
        for pop, group in [("Complete", complete), ("All matched", matched)]:
            n = len(group)
            for name, i in zip(names, (2, 5, 8)):
                b = sum(r[i] == r[0] for r in group)
                m = sum(r[i] is None for r in group)
                write([label, pop, name, n, b, m, round(100*b/n, 2),
                       round(100*(b+m)/n, 2)])
        print(label, "control only at baseline, both mutants only at baseline,"
              " control only at baseline with identical mutant labels")
        print(sum(r[2] == r[0] != r[5] and r[8] != r[0] for r in complete),
              sum(r[2] != r[0] == r[5] == r[8] for r in complete),
              sum(r[2] == r[0] != r[5] == r[8] for r in complete))
print("Approximate hazard ratios within groups and ratio of ratios",
      1.29, 2.17/1.68, (2.17/1.68)/1.29)
