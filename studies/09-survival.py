"""Study 09. Python 3.10+, openpyxl. Run from the input workbook directory."""
import csv
from hashlib import sha256
from pathlib import Path
import openpyxl

file = Path('41593_2025_2118_MOESM3_ESM.xlsx')
if sha256(file.read_bytes()).hexdigest() != '364e4368a1c560b83ebf6acc93822f4d704ba74fb0d68293ac097be1f0d7d71d':
    raise ValueError('Review workbook revision')
book = openpyxl.load_workbook(file, read_only=True, data_only=True)
def rows(n):
    return [r for r in list(book[f'Table {n}'].values)[3:] if r[0]]
expression, splice, selected = map(rows, (4,6,7))
book.close()
if [len(x) for x in (expression,splice,selected)] != [192,586,2]:
    raise ValueError('Review table coverage')
if any(r[5]>=.05 for r in expression) or any(r[4]>=.05 for r in splice):
    raise ValueError('Review significant lists')

def genes(row):
    return {s.strip() for s in (row[5] or '').split(',')}

folder = Path(__file__).parent
with (folder/'08-recovery.csv').open() as src:
    panel = [r for r in csv.DictReader(src) if r['figure'].startswith('10')
             and r['measure'] not in ('ACTIN','POM121')]
if len(panel)!=18:
    raise ValueError('Review panel')
with (folder/'09-survival.csv').open('w',newline='') as out:
    w = csv.writer(out,lineterminator='\n')
    w.writerow(['study08_measure','closer_in_all_five','gene','expression_list_rows',
                'splice_list_clusters','table7_adjusted_p','same_category_gene_list_hit'])
    for row in panel:
        target = row['measure']
        gene = target.removesuffix('_CE').removeprefix('truncated_')
        e = sum(r[1]==gene for r in expression)
        s = len({r[0] for r in splice if gene in genes(r)})
        p = [r[4] for r in selected if gene in genes(r)]
        hit = s if gene != target else e
        w.writerow([target,int(row['lines_closer_matched']=='5'),gene,e,s,
                    round(min(p),7) if p else 'NA',int(hit>0)])
