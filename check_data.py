"""Validate the headers of locally supplied data without uploading them."""
from pathlib import Path
import sys, csv
if len(sys.argv)!=2 or sys.argv[1] not in ('V1','V2','V3'):
    raise SystemExit('Usage: python check_data.py V3')
data=Path(__file__).parent/sys.argv[1]/'data'
problems=[]
for template in sorted(data.glob('*.schema.csv')):
    path=template.with_name(template.name.replace('.schema.csv','.csv'))
    if not path.exists():
        problems.append(f'Missing {path.name}')
        continue
    with path.open(encoding='utf-8-sig',newline='') as handle:
        rows=csv.reader(handle)
        fields=set(next(rows,[]))
        missing=set(next(csv.reader([template.read_text(encoding="utf-8-sig")])))-fields
        if missing or not next(rows,[]):
            problems.append(f'{path.name} missing fields {sorted(missing)} or no records')
if problems:
    raise SystemExit(chr(10).join(problems))
print('Required headers and non-empty data verified. Check dates and units separately.')
