"""Descriptive donor summaries of Table S3. Python 3.10+ and openpyxl."""
import csv
import hashlib
from pathlib import Path
from statistics import median

import openpyxl

source = Path('NIHMS1961509-supplement-3.xlsx')
if hashlib.sha256(source.read_bytes()).hexdigest() != 'cf9dae8aa456369956b36a25542352a13f68c2309c38c6e172d7877010d94bcf':
    raise ValueError('Review updated input')
book = openpyxl.load_workbook(source, read_only=True, data_only=True)
rows = iter(book['HCMP_1unique_NormAbund'].values)
header = [next(rows) for _ in range(7)]
targets = ['LAMP2', 'LAMP1', 'HSPA8', 'SQSTM1', 'PSMB5', 'GEMIN4', 'GEMIN8']
signals = {}
for row in rows:
    gene = row[2]
    if gene in targets:
        if gene in signals:
            raise ValueError(gene)
        signals[gene] = row
book.close()
print('No matching symbol:', sorted(set(targets)-set(signals)))
groups = {}
for i, donor in enumerate(header[4]):
    if i >= 3 and donor:
        stage = header[3][i].strip()
        groups.setdefault((donor, stage), []).append(i)
if len(groups) != 14 or sum(map(len, groups.values())) != 100:
    raise ValueError('Review sample groups')
with Path(__file__).with_suffix('.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['donor','inclusions','cells','measure','observed','median','loo_min','loo_max'])
    for donor in sorted({d for d, s in groups}):
        for stage in (['CTL'] if donor.startswith('CTL') else ['NON','MLD','MOD','SEV']):
            ids = groups[donor, stage]
            data = {g: [v[i] for i in ids if v[i] is not None] for g,v in signals.items()}
            data['LAMP2/LAMP1'] = [signals['LAMP2'][i]/signals['LAMP1'][i] for i in ids
                                    if signals['LAMP2'][i] is not None and (signals['LAMP1'][i] or 0)>0]
            for g, vals in data.items():
                loo = [median(vals[:j]+vals[j+1:]) for j in range(len(vals))] if len(vals)>1 else []
                stats = [median(vals) if vals else None, min(loo,default=None), max(loo,default=None)]
                writer.writerow([donor,stage,len(ids),g,len(vals),
                                 *['NA' if x is None else round(x,6) for x in stats]])
