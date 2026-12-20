"""Run with Python 3.10+, openpyxl, NumPy and SciPy. See 13-persistence.md."""
from pathlib import Path
import csv
from hashlib import sha256
import numpy as np
from openpyxl import load_workbook


def workbook(n, digest):
    p = Path(f'41467_2025_62482_MOESM{n}_ESM.xlsx')
    if sha256(p.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Check file version: {p}')
    return load_workbook(p, data_only=True, read_only=True)

meta = workbook(4, '02cf324b034ac6137686b69c3db5ac61e3b3c7961bb9e7d2c38d59b676951883')
source = workbook(10, 'a0ed9710a01546f6571902809214fc8bbdee76790fff656cd1325971cc73efbf')
def keyed(rows):
    out = {}
    for row in rows:
        if row[0] is None:
            continue
        if row[0] in out:
            raise ValueError('Duplicate line')
        out[row[0]] = row
    return out

labels = keyed(list(meta.active.values)[1:])
pore = keyed(list(source['Figure 8'].values)[2:182])
rna = keyed(list(source['Figure 3'].values)[2:182])
if len(pore)!=180 or pore.keys()!=rna.keys() or len(labels)!=179 or not labels.keys() <= pore.keys():
    raise ValueError('Recheck coverage')
if any(r[0]!=r[7] for r in pore.values()):
    raise ValueError('Mismatched imaging blocks')
# Only use labels from the authors. Never infer a phenotype for the missing line.
ids = sorted(k for k in labels if labels[k][1]=='sALS')
controls = sorted(k for k in labels if labels[k][1]=='Control')
if len(controls)!=33 or len(ids)!=128:
    raise ValueError('Review label counts')

headers = list(source['Figure 3'].values)[1]
days = list(source['Figure 3'].values)[0]
if [days[j] for j in (1,14,27)] != ['Day 32','Day 46','Day 60']:
    raise ValueError('Review times')
out = [['target','control_quantile','sALS_above32','sALS_above46','sALS_above60',
        'sALS_both46_60','control_both46_60','sALS60_median','control60_median','control60_cutoff']]
for j in range(1,13):
    cols = [j,j+13,j+26]
    if len({headers[i] for i in cols})!=1:
        raise ValueError('Review marker order')
    x,c = [np.array([[rna[k][i] for i in cols] for k in group],float) for group in (ids,controls)]
    if not np.isfinite(x).all() or not np.isfinite(c).all():
        raise ValueError('Check missing measurements')
    for q in (1,.975,.95,.90):
        threshold = np.quantile(c,q,axis=0)
        above = x>threshold
        out.append([headers[j],q,*above.sum(axis=0),above[:,1:].all(axis=1).sum(),
                    (c>threshold)[:,1:].all(axis=1).sum(),np.median(x[:,2]),
                    np.median(c[:,2]),round(threshold[2],6)])
with Path(__file__).with_suffix('.csv').open('w',newline='') as stream:
    csv.writer(stream,lineterminator='\n').writerows(out)
