"""Validate the data and render the private reading copies with the standard library."""
from pathlib import Path
from collections import Counter
from html import escape as esc
import json, csv, re
root=Path(__file__).resolve().parent
def write(name, value):
    (root/name).write_text(value.strip()+'\n', encoding='utf-8')
with (root/'catalog.csv').open(encoding='utf-8') as file:
    header,*rows=csv.reader(file)
sources=json.loads((root/'sources.json').read_text(encoding='utf-8'))
labels={u:k for k,(t,u) in sources.items()}
assert len(labels)==len(sources)
assert all(u=='https://arxiv.org/abs/'+k and re.fullmatch(r'(?:hep-th/\d{7}|\d{4}\.\d{4,5})v\d+',k)
           or (k=='Moore' and u.startswith('https://github.com/long-mathematics/')) for u,k in labels.items())
assert len(set(r[0] for r in rows))==len(set(r[4] for r in rows))==len(rows)
assert set(labels)=={url for r in rows for url in r[-1].split()}
counts=Counter()
md=['# Swampland research catalog','', '[Guide and ratings](README.md) · [First investigations](NOTES.md) · [Source titles](SOURCES.md)','',
    'Scores run from 1 to 10. Importance rates a resolution, fit measures overlap with our research and approachability rates the first check. Challenged claims are retained for context.','']
sections=[]
out=[]
notes={'F20':'counting-pairs','F02':'finite-fibers','F01':'finite-fibers','D19':'class-s-diameter','D20':'class-s-diameter','F06':'tadpole-normalizations','L04':'six-dimensional-bounds'}
for row in rows:
    ident,area,kind,status,name,imp,fit,app,claim,check,refs=row
    assert all(x.strip() and '|' not in x for x in row)
    counts[ident[0]]+=1
    assert ident==f'{ident[0]}{counts[ident[0]]:02d}'
    assert all(1<=int(s)<=10 for s in (imp,fit,app))
    assert kind in ('Core','Variant','Related') and status in ('Challenged','Open','Debated','Partial')
    if area not in sections:
        sections.append(area)
        md.extend([f'<a name="{ident[0].lower()}"></a>',f'## {area}','','| ID and target | Scope | Importance | Fit | Approachability | Claim and first check | Sources |','|---|---|---:|---:|---:|---|---|'])
    links=' · '.join(f'[{labels[u]}]({u})' for u in refs.split())
    code=f'[{ident}](NOTES.md#{notes[ident]})' if ident in notes else ident
    md.append(f'| **{code}** {name} | {kind} · {status} | {imp} | {fit} | {app} | {claim} <br> **First check** · {check} | {links} |')
    links=' '.join(f'<a title="{esc(sources[labels[u]][0])}" href="{u}" rel="noreferrer" target="_blank">{labels[u]}</a>' for u in refs.split())
    scores=''.join(f'<td class="num n{s}">{s}</td>' for s in (imp,fit,app))
    out.append(f'<tr data-a="{esc(area)}" data-k="{kind}" data-s="{status}" data-i="{imp}" data-f="{fit}" data-p="{app}"><td><small>{ident} &nbsp; / &nbsp; {kind}</small><b>{esc(name)}</b><span class="{status}">{status}</span></td>{scores}<td>{esc(claim)}<div>{links}</div></td><td>{esc(check)}</td></tr>')
write('CATALOG.md','\n'.join(md).replace('\n<a id','\n\n<a id'))
write('SOURCES.md','# Sources by identifier\n\n[Catalog](CATALOG.md) · Versions used for screening. Each catalog row links to its supporting sources.\n\n'+'\n'.join(f'- [{k}]({u}) · {t}' for k,(t,u) in sources.items()))
def menu(key,label,values):
    opt=''.join(f'<option>{esc(v)}</option>' for v in values)
    return f'<select id="{key}" aria-label="{label}"><option value="">{label}</option>{opt}</select>'
filters=menu('area','All areas',sections)+menu('kind','All kinds',['Core','Variant','Related'])+menu('status','All statuses',['Open','Partial','Debated','Challenged'])
html=(root/'template.html').read_text(encoding='utf-8')
write('swampland.html',html.replace('@@filters',filters).replace('@@rows','\n'.join(out)).replace('@@count',str(len(rows))))
print(len(rows),'rows,',len(labels),'sources,',dict(counts))
