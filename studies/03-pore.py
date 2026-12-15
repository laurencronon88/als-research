"""Python 3.10+. Run in the folder containing the three files listed in 03-pore.md."""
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
genes = ('SNRPD1',) if smd1 else ('CHMP7','POM121','SUN1')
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

out = Path(__file__).with_name('04-regions.csv' if smd1 else '03-pore.csv')
with out.open('w',newline='') as stream:
    writer = csv.writer(stream,lineterminator='\n')
    writer.writerow(['gene','series_case','spinal_samples','spinal_mean_RPKM','oculomotor_RPKM','ocular_over_spinal'])
    for gene in genes:
        for donor in pairs:
            spinal, ocular = [[values[gene][k] for k,d in als.items()
                               if donor==d and k.startswith(region+'_')] for region in ('SC','OMN')]
            if len(ocular)!=1 or min(spinal)<=0:
                raise ValueError('Check sample count and denominator')
            ref = statistics.mean(spinal)
            writer.writerow([gene,donor,len(spinal),round(ref,6),round(ocular[0],6),round(ocular[0]/ref,4)])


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
for gene in genes:
    medians = []
    for region in ['SC','OMN']:
        donors = {}
        for label,n,total in zip(labels,targets[gene],totals):
            if label.startswith(region+'_'):
                donors.setdefault(control[label],[]).append(n*1e6/total)
        medians.append(statistics.median(statistics.mean(v) for v in donors.values()))
    print(gene,'control spinal and oculomotor median CPM',*medians)

