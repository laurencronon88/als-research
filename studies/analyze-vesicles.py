"""Python 3.10+, standard library. See 02-vesicle-results.md for inputs."""
import csv
import gzip
import hashlib
import itertools
import math
import re
import statistics as st
import sys
import tarfile
from pathlib import Path

targets = ['hsa-miR-124-3p', 'hsa-miR-9-5p']
soft, raw = map(Path, sys.argv[1:])
out = Path(__file__).resolve().parent
for path, digest in [(soft, '7aea3e0f88daca4aa2a7a8c7ece5bc7e6ffe439cf1d088b4802761bbe0cad994'),
                     (raw, '996d7e7792e56e6d63842afe0b7f2a6fcc7f0f78fa2dae25a3df954f333726ff')]:
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Check archive version for {path}')

def write(name, rows):
    with (out / name).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def field(s, pattern):
    hits = re.findall(pattern, s, re.M)
    if len(hits) != 1:
        raise ValueError(pattern)
    return hits[0].strip()

with gzip.open(soft, 'rt') as stream:
    samples = {}
    for section in re.split(r'^\^SAMPLE = ', stream.read(), flags=re.M)[1:]:
        key = section.splitlines()[0].strip()
        if key in samples:
            raise ValueError(key)
        samples[key] = section

inventory, measures = [], []
seen = set()
with tarfile.open(raw) as archive:
    for member in archive:
        key = member.name.split('_')[0]
        s = samples[key]
        if key in seen or member.name not in s:
            raise ValueError(member.name)
        seen.add(key)
        title = field(s, r'^!Sample_title = (.*)')
        tissue = field(s, r'^!Sample_characteristics_ch1 = tissue: (.*)')
        group = field(s, r'^!Sample_characteristics_ch1 = casegroup: (.*)')
        batch = field(s, r'^!Sample_characteristics_ch1 = cartridge: (.*)')
        rcc = gzip.decompress(archive.extractfile(member).read()).decode('latin1')
        if batch not in field(rcc, r'^CartridgeID,(.*)').split() or group not in ('ALS','Ctrl'):
            raise ValueError(key)
        inventory.append(dict(accession=key, title=title, group=group, cartridge=batch,
                              source='https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc='+key))
        neg, counts = [], {}
        for row in csv.reader(rcc.splitlines()):
            if len(row) != 4:
                continue
            kind, name, _, val = row
            if kind == 'Negative':
                neg.append(int(val))
            if name.split('|')[0] in targets:
                counts[name.split('|')[0]] = int(val)
        if len(neg) != 8 or len(counts) != 2:
            raise ValueError(key)
        for target in targets:
            norm = float(field(s, '^'+re.escape(target)+r'\t(.*)'))
            measures.append(dict(accession=key, tissue=tissue, group=group, cartridge=batch,
                target=target, normalized=norm, raw=counts[target],
                above1=int(counts[target] > st.mean(neg)+st.stdev(neg)),
                above2=int(counts[target] > st.mean(neg)+2*st.stdev(neg))))
if len(seen) != 60 or seen != set(samples):
    raise ValueError('Incomplete input')
write('GSE179819.csv', sorted(inventory, key=lambda x:x['accession']))
write('GSE179819-targets.csv', sorted(measures, key=lambda x:(x['accession'],x['target'])))

def difference(a,b):
    return st.median(a)-st.median(b)

def permutation(a,b):
    pool = a+b
    observed = abs(difference(a,b))
    hits = total = 0
    for ix in itertools.combinations(range(len(pool)),len(a)):
        delta = difference([pool[i] for i in ix],[x for i,x in enumerate(pool) if i not in ix])
        hits += abs(delta) >= observed-1e-10
        total += 1
    return hits / total

summary = []
for tissue,batch in sorted({(m['tissue'],m['cartridge']) for m in measures}):
    for target in targets:
        groups = [[m for m in measures if (m['tissue'],m['cartridge'],m['target'],m['group'])
                   == (tissue,batch,target,g)] for g in ['ALS','Ctrl']]
        if not all(groups):
            continue
        a,b = [[m['normalized'] for m in group] for group in groups]
        loo = [difference(a[:i]+a[i+1:],b) for i in range(len(a))]
        loo += [difference(a,b[:i]+b[i+1:]) for i in range(len(b))]
        result = dict(tissue=tissue,cartridge=batch,target=target)
        for g,rows in zip(['ALS','Ctrl'],groups):
            result[g+'_n'] = len(rows)
            for col in ['normalized','raw','above1','above2']:
                fun = sum if col.startswith('above') else st.median
                result[g+'_'+col] = round(fun(r[col] for r in rows),4)
        result.update(delta=round(difference(a,b),4),loo_min=round(min(loo),4),
                      loo_max=round(max(loo),4),permutation_p=round(permutation(a,b),6))
        summary.append(result)
write('GSE179819-summary.csv',summary)

