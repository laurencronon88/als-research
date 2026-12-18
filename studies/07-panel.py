"""Run with Python 3.10+, openpyxl, NumPy and SciPy. See 07-timing.md."""
from pathlib import Path
import csv
from hashlib import sha256
import numpy as np
from openpyxl import load_workbook
from scipy.stats import rankdata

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
names = list(source['Figure 3'].values)[1]
if names[1:13] != names[27:39] or names[11] != 'Truncated STMN2' or len(ids)!=128:
    raise ValueError('Review RNA labels')
x = np.array([[pore[k][1],pore[k][8],pore[k][10],*rna[k][1:13],*rna[k][27:39]] for k in ids],float)
if not np.isfinite(x).all():
    raise ValueError('Missing value')
def partial(p,y,adjust):
    design = np.column_stack([np.ones(len(p)),*adjust])
    z = np.column_stack([p,y])
    residuals = z - design @ np.linalg.lstsq(design,z,rcond=None)[0]
    return np.corrcoef(residuals.T)[0,1]

def analyze(a):
    ranks = rankdata(a,axis=0)
    ch,baseline,pom = ranks[:,:3].T
    early,late = ranks[:,3:15], ranks[:,15:]
    # Exclude truncated STMN2 from the composite. Recompute ranks in every resample.
    scores = [rankdata(np.delete(m,10,axis=1).mean(axis=1)) for m in (early,late)]
    return [partial(pom,y,[ch,baseline,e]) for e,y in zip(early.T,late.T)] + [
        partial(pom,scores[1],[ch,baseline,scores[0]])]

rng = np.random.default_rng(20261218)
boot = [analyze(x[rng.integers(len(x),size=len(x))]) for _ in range(2000)]
with Path(__file__).with_suffix('.csv').open('w',newline='') as out:
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(['day60_outcome','lines','partial_rank_r','pointwise_low','pointwise_high'])
    for name,*vals in zip([*names[1:13],'Mean rank excluding STMN2'],analyze(x),*np.percentile(boot,[2.5,97.5],axis=0)):
        writer.writerow([name,len(x),*[round(float(v),4) for v in vals]])
