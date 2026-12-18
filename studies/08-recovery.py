"""Reanalyze Figure 10 and supplemental Figures 19 and 20. Python 3.10+, openpyxl."""
import csv
from hashlib import sha256
from pathlib import Path
from statistics import median
from string import ascii_lowercase
import openpyxl

path = Path('41467_2025_62482_MOESM10_ESM.xlsx')
if sha256(path.read_bytes()).hexdigest() != 'a0ed9710a01546f6571902809214fc8bbdee76790fff656cd1325971cc73efbf':
    raise ValueError('Review input revision')
book = openpyxl.load_workbook(path, read_only=True, data_only=True)
names = ('ELAVL3 PFKP RCAN1 SELPLG STMN2 UNC13A ACTIN POM121 ACTL6B_CE ARHGAP32_CE '
         'CAMK2B_CE CDK7_CE DNM1_CE HDGFL2_CE MYO18A_CE NUP188_CE POLDIP3_CE SYT7_CE '
         'truncated_STMN2 UNC13A_CE').split()
labels = [f'{group} {n}' for group in ['Control','sALS'] for n in range(1,6)]
result = [['figure','measure','control_GFP','control_OE','sALS_GFP','sALS_OE',
           'gap_GFP','gap_OE','lines_closer_matched','lines_closer_fixed_GFP']]

def compare(rows, i, j, fig, name):
    if rows[i+1][j+1:j+3] != ('GFP','POM121 OE'):
        raise ValueError(name)
    block = rows[i+2:i+12]
    if [row[j] for row in block] != labels:
        raise ValueError(fig)
    a,b = [[row[c] for row in block] for c in (j+1,j+2)]
    ca,cb,sa,sb = map(median,(a[:5],b[:5],a[5:],b[5:]))
    def closer(ref):
        return sum(round(abs(y-ref),10)<round(abs(x-ca),10) for x,y in zip(a[5:],b[5:]))
    result.append([fig,name,*[round(v,7) for v in (ca,cb,sa,sb,abs(sa-ca),abs(sb-cb))],
                   closer(cb),closer(ca)])

rows = list(book['Figure 10'].values)
for n,name in enumerate(names):
    i,j = 14*(n//4),4*(n%4)
    if rows[i][j] != ascii_lowercase[n]:
        raise ValueError(name)
    compare(rows,i,j,'10'+ascii_lowercase[n],name)
for number,name in [(19,'CHMP7'),(20,'import_reporter')]:
    compare(list(book[f'Supplemental Figure {number}'].values),0,0,f'S{number}',name)
book.close()
with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
    csv.writer(f,lineterminator='\n').writerows(result)
