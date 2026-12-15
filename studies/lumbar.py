"""Run with Python 3.10+ and the two public files specified in 02-lumbar.md."""
import gzip, re, statistics, sys, tarfile
from collections import Counter

# Exact study codes explicitly categorized in the companion panel of GSE52947.
# This is an exploratory label sensitivity analysis pending investigator confirmation.
labels = {k: 'candidate' for k in ('001','002','004','005','007','015')}
labels.update({'006':'familial','013':'familial'})
with tarfile.open(sys.argv[2]) as archive:
    batches = {}
    for item in archive:
        s = gzip.decompress(archive.extractfile(item).read()).decode('latin1')
        batches[item.name] = re.search(r'CartridgeID,hsa lumbar ([12])\b',s)[1]
with gzip.open(sys.argv[1], 'rt') as stream:
    blocks = stream.read().split('^SAMPLE = ')[1:]
rows = []
for s in blocks:
    title = re.search(r'!Sample_title = (.*)',s)[1].strip()
    name = re.search(r'!Sample_supplementary_file = .*/(.*)',s)[1].strip()
    if not name.startswith(s.splitlines()[0].strip()+'_'):
        raise ValueError(name)
    group = 'control' if title.startswith('HC ') else labels.get(re.fullmatch(r'ALS 701-(\d+)',title)[1],'unknown')
    values = [float(re.search('^hsa-miR-'+target+r'\t(.+)',s,re.M)[1]) for target in ['9-5p','124-3p']]
    rows.append((batches[name], group, *values))
if Counter(r[1] for r in rows) != {'control':10,'candidate':6,'familial':2,'unknown':2}:
    raise ValueError('Check panel labels')
for batch in ['1','2']:
    for group in ['control','candidate','all ALS']:
        subset = [r for r in rows if r[0]==batch and (r[1]==group or (group=='all ALS' and r[1]!='control'))]
        print(batch, group, len(subset), *[statistics.median(r[i] for r in subset) for i in (2,3)])
