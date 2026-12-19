"""Run with Python 3.10+, openpyxl, NumPy and SciPy. See 10-exceptions.md."""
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
def summarize(data,ref,q):
    start,all_days,pom,ran,n,persist = classify(data,ref,q)
    output = []
    for name,group in [('all',n>=0),('day18_no_high',start),('never_high',all_days),('ever_high',~all_days)]:
        output.append([name,*[int((group & mask).sum()) for mask in
            [n>=0,pom,ran,pom&ran,n>=2,persist>=2,pom&ran&(n>=2),pom&ran&(persist>=2)]]])
    return output
with Path(__file__).with_suffix('.csv').open('w',newline='') as stream:
    w = csv.writer(stream,lineterminator='\n')
    w.writerow(['reference','CHMP7_group','lines','low_POM121','low_Ran','both_low','RNA2_day60','RNA2_repeated','both_low_RNA2_day60','both_low_RNA2_repeated'])
    for q in [1,.975,.95]:
        for row in summarize(a,b,q):
            w.writerow([q,*row])
    loo = [summarize(a,np.delete(b,i,axis=0),1) for i in range(len(b))]
    for j in range(4):
        for fn in (min,max):
            w.writerow(['omit_control_'+fn.__name__,loo[0][j][0],*[fn(x[j][k] for x in loo) for k in range(1,9)]])

# Post hoc diagnostics. No identifiers are exported.
names = list(source['Figure 3'].values)[1]
if names[14:26]!=names[27:39]:
    raise ValueError('RNA order')
_,never,_,ran,_,p = classify(a,b)
subset = never & (p>=2)
repeated = (a[:,7:19]>b[:,7:19].max(0)) & (a[:,19:]>b[:,19:].max(0))
print('Repeated RNA counts among exceptions:',dict(zip(names[14:26],repeated[subset].sum(0).tolist())))
print('Within both CHMP7 bounds:',int((subset & (a[:,:5]>=b[:,:5].min(0)).all(1)).sum()))
print('Day 32 POM121 ranges:',[(x[:,5].min(),x[:,5].max()) for x in (a,b)])
for multiplier in (1,1.1,1.25,1.5):
    strong = ((a[:,7:19]>multiplier*b[:,7:19].max(0)) &
              (a[:,19:]>multiplier*b[:,19:].max(0))).sum(1)>=2
    group = never & strong
    print('Multiplier, lines, with low Ran and POM121 below 80% of control median:',
          multiplier,int(group.sum()),int((group & ran & (a[:,5]<.8*np.median(b[:,5]))).sum()))

for name,mask in [('never high',subset),('ever high',~never & (p>=2))]:
    print(name,int(mask.sum()),'STMN2 or UNC13A repeated:',int(repeated[mask,10:].any(1).sum()),
          'all seven repeated:',int(repeated[mask][:,[0,1,2,3,4,6,9]].all(1).sum()))
