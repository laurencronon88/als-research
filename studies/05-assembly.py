"""Python 3.10+. Run in the folder containing the six files listed in 05-assembly.md."""
import sys
import csv
import gzip
import re
import statistics
from pathlib import Path

def regions(series):
    result = {}
    with gzip.open(f'GSE{series}_family.soft.gz','rt') as src:
        for block in src.read().split('^SAMPLE = ')[1:]:
            donor = int(re.search(r'case number \(refer to table in paper\): (\d+)',block)[1])
            if series == 115130:
                label = re.search(r'^!Sample_description = (\S+)',block,re.M)[1]
            else:
                label = re.search(r'^!Sample_title = .*?\[(\w+)\]',block,re.M)[1]
            if label in result:
                raise ValueError(label)
            result[label] = donor
    return result

for series, size in [(93939,39),(115130,14)]:
    data = regions(series)
    if len(data) != size:
        raise ValueError('Review updated series')
    sc, omn = [{d for label,d in data.items() if label.startswith(region+'_')}
               for region in ('SC','OMN')]
    print(series,'spinal',len(sc),'oculomotor',len(omn),'paired',len(sc & omn))
    if series == 115130:
        als, pairs = data, sorted(sc & omn)

if sys.argv[1:] not in ([], ['--smd1']):
    raise SystemExit('Use no option or --smd1')
smd1 = bool(sys.argv[1:])
genes = ('SNRPD1','CLNS1A','PRMT5','WDR77','GEMIN2','DDX20','GEMIN4','GEMIN5','GEMIN6','GEMIN7','GEMIN8','LAMP2','HSPA8','SQSTM1','PSMB5')
from statistics import mean, median
import hashlib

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
    spinal = {}
    for gene,*row in reader:
        gene = {'ICln':'CLNS1A','SIP1':'GEMIN2','DP103':'DDX20'}.get(gene,gene)
        if gene in genes:
            if gene in spinal or len(row)-3 != len(cols):
                raise ValueError(gene)
            spinal[gene] = dict(zip(cols,map(float,row[:-3])))
if set(labels)-set(cols)!={'85a'} or set(cols)-set(labels)!={'42c'} or len(cols)!=21:
    raise ValueError('Review sample mapping')
groups = [[k for k in cols if labels.get(k)==g] for g in ('Control','sALS')]
if list(map(len,groups)) != [8,12]:
    raise ValueError(groups)
with gzip.open('GSE115130_GEO_ALS_RPKMS_SC_OMN.txt.gz','rt') as src:
    table = csv.reader(src,delimiter='\t')
    labels = next(table)[1:]
    if len(labels) != len(als) or set(labels) != set(als):
        raise ValueError('Check sample mapping')
    values = {}
    for gene,*row in table:
        if gene in genes:
            if gene in values or len(row) != len(labels):
                raise ValueError(gene)
            values[gene] = dict(zip(labels,map(float,row)))

# Unpaired background comparison only. Never pool raw counts with RPKM.
import openpyxl
control = regions(93939)
book = openpyxl.load_workbook('GSE93939_GEO_counts_human_LCM.xlsx',read_only=True)
rows = iter(book['counts'].values)
labels = next(rows)[1:]
if set(labels)!=set(control) or len(labels)!=len(control):
    raise ValueError('Check control labels')
totals = [0]*len(labels)
targets = {}
for gene,*row in rows:
    totals = [a+b for a,b in zip(totals,row)]
    if gene in genes:
        if gene in targets:
            raise ValueError(gene)
        targets[gene] = row
book.close()
regions_ctl = ('SC','OMN','Onuf')
cases = [{d for k,d in control.items() if k.startswith(r+'_')} for r in regions_ctl]
if sum(map(len,cases)) != len(set.union(*cases)):
    raise ValueError('Review control pairing')
if list(map(len,cases))!=[7,12,3] or pairs!=[1,2,3]:
    raise ValueError('Check donor counts')
output = [['gene','control_spinal_deposited','sALS_spinal_deposited',
           'ALS_OMN_over_SC_case1','ALS_OMN_over_SC_case2','ALS_OMN_over_SC_case3',
           'control_SC_CPM','control_OMN_CPM','control_Onuf_CPM']]
for gene in genes:
    result = [median(spinal[gene][k] for k in group) if gene in spinal else None for group in groups]
    for donor in pairs:
        if gene not in values:
            result.append(None)
            continue
        sc,om = [mean(values[gene][k] for k,d in als.items() if d==donor and k.startswith(r+'_'))
                 for r in ('SC','OMN')]
        result.append(om/sc if sc>0 else None)
    for region in regions_ctl:
        donors = {}
        if gene in targets:
            for label,n,total in zip(labels,targets[gene],totals):
                if label.startswith(region+'_'):
                    donors.setdefault(control[label],[]).append(n*1e6/total)
        result.append(median(map(mean,donors.values())) if donors else None)
    output.append([gene]+['NA' if v is None else round(v,5) for v in result])
write('05-assembly.csv',output)

