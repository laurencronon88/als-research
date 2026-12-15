"""Count donor coverage from McLellan et al. Table S1. Requires Python 3 and pdftotext."""
import hashlib
from pathlib import Path
import subprocess
import sys

source = Path(sys.argv[1])
if hashlib.sha256(source.read_bytes()).hexdigest() != '996b31c65e653e29d6ea2bb4b73fa542a236aaa822e602da08e38aa8b7b43f13':
    raise ValueError('Check supplementary PDF version')
page = subprocess.check_output(['pdftotext','-f','1','-l','1','-layout',str(source),'-'],text=True)
groups = {'Control':{},'Sporadic ALS':{}}
for line in page.split('Table S1')[1].split('*9=')[0].splitlines():
    for name, records in groups.items():
        if name not in line:
            continue
        key, *fields = line.split()
        flags = fields[-4:]
        if key in records or len(flags)!=4 or any(x not in ('-',v) for x,v in zip(flags,['9','124','9','124'])):
            raise ValueError('Check table extraction')
        records[key] = [x!='-' for x in flags]
if [len(v) for v in groups.values()] != [5,11]:
    raise ValueError('Incomplete donor table')
print('group,marker,spinal,oculomotor,both_regions')
for name, records in groups.items():
    for i,marker in enumerate(['miR-9-5p','miR-124-3p']):
        counts = [sum(all(row[j] for j in indices) for row in records.values())
                  for indices in [(i,),(i+2,),(i,i+2)]]
        print(name,marker,*counts,sep=',')
    print(name,'both_markers',sum(a and b for a,b,c,d in records.values()),
          sum(c and d for a,b,c,d in records.values()),sum(map(all,records.values())),sep=',')
