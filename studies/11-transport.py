"""Run with Python 3.10+, openpyxl, NumPy and SciPy. See 11-transport.md."""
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
def panel(keys):
    data = []
    for k in keys:
        p = pore[k]
        if not all(p[i]==k for i in (0,7,14,21)):
            raise ValueError('Review imaging identifiers')
        data.append([*p[1:6],p[10],p[18],*rna[k][14:26],*rna[k][27:39]])
    a = np.asarray(data,float)
    if not np.isfinite(a).all() or a.shape!=(len(keys),31):
        raise ValueError('Review data')
    return a

def classify(a,ref,q=1):
    high = a > np.quantile(ref,q,axis=0)
    low = a < np.quantile(ref,1-q,axis=0)
    n = high[:,19:].sum(axis=1)
    persistent = (high[:,7:19] & high[:,19:]).sum(axis=1)
    return (~high[:,0],~high[:,:5].any(axis=1),low[:,5],low[:,6],n,persistent)
a,b = panel(ids),panel(controls)

expr = keyed(list(source['Figure 1'].values)[2:182])
treated = keyed(list(source['Supplemental Figure 17'].values)[1:])
if expr.keys()!=pore.keys() or len(treated)!=44 or not treated.keys()<=labels.keys():
    raise ValueError('Check expression or intervention panel')
def measures(keys):
    data = [[pore[k][10]/pore[k][8],pore[k][18]/pore[k][15],pore[k][26]/pore[k][24],
             *pore[k][24:27],expr[k][19],expr[k][23],expr[k][25],expr[k][26],labels[k][3]] for k in keys]
    data = np.array(data,float)
    if not np.isfinite(data).all():
        raise ValueError('Incomplete data')
    return data
x,ref = measures(ids),measures(controls)
rows = [['group','lines','matched_S17','age_median','POM_pct','Ran_pct','TDP_pct',
         'TDP_drop_gt10','TDP_drop_gt20','TDP_low32','TDP_low46','TDP_low60',
         'ELAVL3_low60','STMN2_low60','ACTIN_low60','POM121_RNA_low60']]
def summarize(label,mask):
    z = x[mask]
    covered = sum(k in treated for k in np.array(ids)[mask])
    rows.append([label,len(z),covered,np.median(z[:,-1]),
                 *np.round((np.median(z[:,:3],axis=0)-1)*100,2),
                 int(sum(z[:,2]<.9)),int(sum(z[:,2]<.8)),
                 *(z[:,3:10]<ref[:,3:10].min(axis=0)).sum(axis=0)])
for q in (1,.975,.95):
    _,never,_,ran,_,persist = classify(a,b,q)
    for positive,tag in [(True,'repeated'),(False,'other')]:
        group = never & ((persist>=2)==positive)
        summarize(f'{q}_never_{tag}',group)
        if q==1:
            summarize('low_Ran_never_'+tag,group&ran)
    if q==1:
        summarize('ever_high',~never)
with Path(__file__).with_suffix('.csv').open('w',newline='') as out:
    csv.writer(out,lineterminator='\n').writerows(rows)
