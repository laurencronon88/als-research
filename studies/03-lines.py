"""Run with Python 3.10+, openpyxl, NumPy and SciPy. See 03-line-analysis.md."""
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
x = np.array([[pore[k][1],pore[k][8],pore[k][10],rna[k][37],rna[k][11]] for k in ids],float)
if x.shape!=(128,5) or not np.isfinite(x).all():
    raise ValueError('Recheck complete cases')
# Columns: CHMP7 day 18, POM121 day 18, POM121 day 32, truncated STMN2 day 60, truncated STMN2 day 32.
def stats(a):
    ch,base,pom,st,early = rankdata(a,axis=0).T
    def corr(y,z,*adjust):
        if adjust:
            design = np.column_stack([np.ones(len(a)),*adjust])
            yz = np.column_stack([y,z])
            y,z = (yz-design@np.linalg.lstsq(design,yz,rcond=None)[0]).T
        return np.corrcoef(y,z)[0,1]
    return [corr(ch,pom),corr(ch,pom,base),corr(ch,st),corr(pom,st),corr(pom,st,ch,base),corr(pom,st,ch,base,early)]
rng = np.random.default_rng(20261215)
boot = [stats(x[rng.integers(len(x),size=len(x))]) for _ in range(3000)]
bounds = np.percentile(boot,[2.5,97.5],axis=0)
loo = np.array([stats(np.delete(x,i,axis=0)) for i in range(len(x))])
tests = ['CHMP7_18 vs POM121_32','CHMP7_18 vs POM121_32 given POM121_18',
         'CHMP7_18 vs truncated_STMN2_60','POM121_32 vs truncated_STMN2_60',
         'POM121_32 vs truncated_STMN2_60 given CHMP7_18 and POM121_18',
         'POM121_32 vs truncated_STMN2_60 given both day 18 measures and truncated_STMN2_32']
with Path(__file__).with_suffix('.csv').open('w',newline='') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(['comparison','n','rank_correlation','bootstrap_low','bootstrap_high','leave_one_out_min','leave_one_out_max'])
    for name,*vals in zip(tests,stats(x),*bounds,loo.min(axis=0),loo.max(axis=0)):
        w.writerow([name,len(x),*[round(float(v),4) for v in vals]])
