"""Python 3.10+ with openpyxl. See 04-smd1.md for source URLs."""
import csv
import gzip
import hashlib
from pathlib import Path
import re
from statistics import median
from openpyxl import load_workbook

def checked(name, digest):
    path = Path(name)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('Review file revision: '+name)
    return path

def write(name, rows):
    with Path(__file__).with_name(name).open('w', newline='') as out:
        csv.writer(out, lineterminator='\n').writerows(rows)

soft = checked('GSE76220_family.soft.gz','4cf47507e8fae0b20c5876320bf6a85bdecef40bb0b88ded57ff1b4705eeefc0')
data = checked('GSE76220_ALS_LCM_RPKM.txt.gz','0ed60c73c1739d3638abffbc09a3a9ea317160714ad9a51fa9df5b05f4e81103')
with gzip.open(soft, 'rt') as src:
    titles = re.findall(r'^!Sample_title = (\d+)_(Control|sALS)$', src.read(), re.M)
labels = {n+('a' if group=='sALS' else 'c'):group for n,group in titles}
with gzip.open(data,'rt') as src:
    reader = csv.reader(src,delimiter='\t')
    cols = next(reader)[1:-3]
    target, = [row[1:-3] for row in reader if row[0]=='SNRPD1']
if len(labels)!=21 or len(cols)!=len(target) or len(set(cols))!=21:
    raise ValueError('Check sample headers')
print('Metadata only',sorted(set(labels)-set(cols)),'matrix only',sorted(set(cols)-set(labels)))
rna = [['scope','group','n','median_deposited_value','leave_one_out_min','leave_one_out_max']]
for scope in ['matched','suffix_only']:
    for suffix, group in [('a','sALS'),('c','Control')]:
        values = [float(v) for name,v in zip(cols,target) if name.endswith(suffix)
                  and (scope=='suffix_only' or labels.get(name)==group)]
        loo = [median(values[:i]+values[i+1:]) for i in range(len(values))]
        rna.append([scope,group,len(values),*[round(x,4) for x in (median(values),min(loo),max(loo))]])
write('04-rna.csv',rna)

protein = checked('NIHMS1961509-supplement-3.xlsx','cf9dae8aa456369956b36a25542352a13f68c2309c38c6e172d7877010d94bcf')
book = load_workbook(protein,read_only=True,data_only=True)
rows = iter(book['HCMP_1unique_NormAbund'].values)
header = [next(rows) for _ in range(7)]
signal, = [r for r in rows if r[0]=='P62314' and r[2]=='SNRPD1']
book.close()
by = {}
for i, donor in enumerate(header[4]):
    if i<3 or donor is None:
        continue
    stage = header[3][i].strip()
    if stage not in ['CTL','NON','MLD','MOD','SEV']:
        raise ValueError(stage)
    by.setdefault((donor,stage),[]).append(signal[i])
if sum(map(len,by.values()))!=100 or len(set(k[0] for k in by))!=5:
    raise ValueError('Recheck sample coverage')
result = [['study_donor','stratum','cells','quantified','median_observed_normalized_abundance']]
for donor in sorted(set(k[0] for k in by)):
    for stage in (['CTL'] if donor.startswith('CTL') else ['NON','MLD','MOD','SEV']):
        vals = by.get((donor,stage),[])
        observed = [v for v in vals if v is not None]
        result.append([donor,stage,len(vals),len(observed),round(median(observed),2) if observed else ''])
write('04-protein.csv',result)
