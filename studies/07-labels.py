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
lamp, = [r for r in rows if r[0]=='P13473' and r[2]=='LAMP2']
book.close()
with Path(__file__).with_suffix('.csv').open('w',newline='') as out:
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(['donor','move','scenarios','positive','min_percent','max_percent'])
    for donor in sorted({s for s in header[4][3:] if s and s.startswith('ALS')}):
        groups = [[v for d,s,v in zip(header[4],header[3],lamp)
                   if d==donor and s.strip()==stage and v is not None] for stage in ('NON','MLD')]
        for i, label in enumerate(('NON to MLD','MLD to NON')):
            changes = []
            if len(groups[i])>1:
                for j in range(len(groups[i])):
                    pair = [g.copy() for g in groups]
                    pair[1-i].append(pair[i].pop(j))
                    changes.append(100*(median(pair[1])/median(pair[0])-1))
            limits = [round(f(changes),3) for f in (min,max)] if changes else ['NA','NA']
            writer.writerow([donor,label,len(changes),sum(v>0 for v in changes),*limits])
