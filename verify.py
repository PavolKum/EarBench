"""Recalculate the study summaries using published counts only."""
import json
import math
import re
from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / 'index.html').read_text(encoding='utf8')
doc = (root / 'RESULTS.md').read_text(encoding='utf8')
table = json.loads(html.split('id="measured">')[1].split('</script>')[0])
rates = table['rates']
rows = [line.split('|')[1:-1] for line in doc.splitlines()
        if re.match(r'^\| [0-9]+ \|', line)]
if len(rows) != 12 or [int(row[0]) for row in rows] != rates:
    raise ValueError('Missing or inconsistent rates')
for j,(name,model) in enumerate(table['models'].items(), 1):
    hits, tracks = model['hits'], model['tracks']
    if hits != [int(row[j]) for row in rows] or not all(0<=v<=64 for v in hits):
        raise ValueError(f'Inconsistent rate counts for {name}')
    if len(tracks)!=8 or sum(hits)!=sum(tracks) or not all(0<=v<=96 for v in tracks):
        raise ValueError(f'Inconsistent recording counts for {name}')
    total = sum(hits)
    p = min(1, 3 * sum(math.comb(768,i) for i in range(total,769)) / 2**768)
    sensitivity = [(total-x)*100/672 for x in tracks]
    bands = [sum(hits[:2]), sum(hits[2:6]), hits[6], sum(hits[7:])]
    line = '| ' + ' | '.join(map(str,[name.title(),*bands,total,f'{total*100/768:.1f}%'])) + ' |'
    if line not in doc:
        raise ValueError(f'Summary mismatch for {name}')
    print(f'{name.title():9} {total}/768  {total*100/768:.1f}%  adjusted p {p:.3g}  '
          f'leave-one-out {min(sensitivity):.1f}-{max(sensitivity):.1f}%')
