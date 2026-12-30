"""Validate the data and render the reading copies with the standard library."""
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
assert all(u=='https://arxiv.org/abs/'+k and re.fullmatch(r'(?:(?:alg-geom|hep-th|math|math-ph)/\d{7}|\d{4}\.\d{4,5})v\d+',k)
           or (k.startswith('hx:') and u=='https://hexagonmath.org/'+k[3:] and re.fullmatch(r'\d{4}\.\d{5}v\d+',k[3:]))
           or (k=='Moore' and u.startswith('https://github.com/long-mathematics/')) for u,k in labels.items())
assert len(set(r[0] for r in rows))==len(set(r[4] for r in rows))==len(rows)
assert set(labels)=={url for r in rows for url in r[-1].split()}
states=['Open','Debated','Partial','Disproved','Disproved here (draft)','Disproved here (submitted)','Proved here (draft)','Challenged',
        'Counterexamples reported','Contradicted in preprint']
counts=Counter()
md=['# Swampland research catalog','', '[Project home](README.md) · [Guide and ratings](GUIDE.md) · [Detailed results](RESULTS.md) · [First investigations](NOTES.md) · [Source titles](SOURCES.md)','',
    'Scores run from 1 to 10. Importance rates a resolution, fit measures overlap with our research and approachability rates the first check. Disproved and challenged claims are retained for context.','']
sections=[]
out=[]
notes={'W24':'heterotic-positive-cone-conjecture','F03':'self-dual-semialgebraicity','F20':'counting-pairs','F17':'rank-two-attractors','F18':'integral-charge-descent','F02':'finite-fibers','F01':'finite-fibers','D19':'class-s-diameter','D20':'class-s-diameter','F06':'tadpole-normalizations','L04':'six-dimensional-bounds'}
for row in rows:
    ident,area,kind,status,name,imp,fit,app,claim,check,refs=row
    assert all(x.strip() and '|' not in x for x in row)
    counts[ident[0]]+=1
    assert ident==f'{ident[0]}{counts[ident[0]]:02d}'
    assert all(1<=int(s)<=10 for s in (imp,fit,app))
    assert kind in ('Core','Variant','Related') and status in states
    if area not in sections:
        sections.append(area)
        md.extend([f'<a name="{ident[0].lower()}"></a>',f'## {area}','','| ID and target | Scope | Importance | Fit | Approachability | Claim and first check | Sources |','|---|---|---:|---:|---:|---|---|'])
    links=' · '.join(f'[{labels[u]}]({u})' for u in refs.split())
    code=f'[{ident}](NOTES.md#{notes[ident]})' if ident in notes else ident
    md.append(f'| **{code}** {name} | {kind} · {status} | {imp} | {fit} | {app} | {claim} <br> **First check** · {check} | {links} |')
    links=' '.join(f'<a title="{esc(sources[labels[u]][0])}" href="{u}" rel="noreferrer" target="_blank">{labels[u]}</a>' for u in refs.split())
    scores=''.join(f'<td class="num n{s}">{s}</td>' for s in (imp,fit,app))
    out.append(f'<tr data-a="{esc(area)}" data-k="{kind}" data-s="{status}" data-i="{imp}" data-f="{fit}" data-p="{app}"><td><small>{ident} &nbsp; / &nbsp; {kind}</small><b>{esc(name)}</b><span class="{status}">{status}</span></td>{scores}<td>{esc(claim)}<div>{links}</div></td><td>{esc(check)}</td></tr>')
write('CATALOG.md','\n'.join(md).replace('\n<a name','\n\n<a name'))
write('SOURCES.md','# Sources by identifier\n\n[Catalog](CATALOG.md) · Versions used for screening. Each catalog row links to its supporting sources.\n\n'+'\n'.join(f'- [{k}]({u}) · {t}' for k,(t,u) in sources.items()))
def menu(key,label,values):
    opt=''.join(f'<option>{esc(v)}</option>' for v in values)
    return f'<select id="{key}" aria-label="{label}"><option value="">{label}</option>{opt}</select>'
filters=menu('area','All areas',sections)+menu('kind','All kinds',['Core','Variant','Related'])+menu('status','All statuses',states)
html=(root/'template.html').read_text(encoding='utf-8')
write('swampland.html',html.replace('@@filters',filters).replace('@@rows','\n'.join(out)).replace('@@count',str(len(rows))))
print(len(rows),'rows,',len(labels),'sources,',dict(counts))

# Generate the project home page from the same IDs, scores and sources as the catalog.
def tsv(path):
    with (root/path).open(encoding='utf-8') as f:
        return list(csv.reader(f,delimiter='\t'))
byid={r[0]:r for r in rows}
def target(k):
    assert k in byid,k
    return f'[{k}](#{k.lower()})'
edges=['| Implication | Reason and scope | Evidence |','| --- | --- | --- |']
for expr,why,src in tsv('relations.tsv'):
    assert '→' in expr
    expr=re.sub(r'[A-Z]\d\d',lambda m: target(m[0]),expr)
    citation=target(src) if src in byid else f'[{src}]({sources[src][1]})'
    edges.append(f'| {expr} | {why} | {citation} |')
scope=dict(tsv('scope.tsv'))
assert set(scope)=={r[0] for r in rows if r[3]=='Partial'}
stat=Counter(r[3] for r in rows)
renamed={'Open':'Unsolved','Debated':'Debated','Partial':'Partial'}
totals=['| Assessment | Entries |','| --- | ---: |']
totals.extend(f'| {renamed.get(k,k)} | {stat[k]} |' for k in states if stat[k])
totals.append(f'| **Total** | **{len(rows)}** |')
register=[' · '.join(f'[{a}](#area-{k.lower()})' for a,k in zip(sections,counts)),
    '', 'The three scores in each row give **importance / research fit / approachability**, each out of 10. A 10 for importance means a breakthrough. Approachability rates a first check. Click a title for its source, or see the [full catalog](CATALOG.md) for all references.']
primary={
    'D03':'2004.10768v2', 'D08':'2407.20316v1', 'D13':'2104.05726v3', 'D14':'2607.20603v1',
    'S01':'1810.05338v2', 'S04':'1810.05338v2', 'W06':'2201.08380v2',
    'F01':'2112.06995v3', 'F10':'2010.09769v2', 'F12':'2108.08309v1', 'F13':'2108.08309v1', 'F15':'2009.12650v2',
    'G03':'hep-th/0509212v2', 'G04':'2412.03640v3', 'G05':'2412.03640v3', 'G09':'2405.11611v3', 'G10':'2405.11611v3', 'G18':'2210.10057v2', 'A01':'1906.05225v2', 'C03':'1810.05506v2',
}
for area,k in zip(sections,counts):
    register.extend(['',f'<a name="area-{k.lower()}"></a>', '',f'### {area}', '',
      '| ID | Question or conjecture | Status | Scores | Statement and scope |','| --- | --- | --- | --- | --- |'])
    for ident,family,kind,status,name,i,f,a,claim,check,refs in rows:
        if family!=area:continue
        assert ident[0]==k
        anchor=f'<a name="{ident.lower()}"></a>{ident}'
        ref=sources[primary[ident]][1] if ident in primary else refs.split()[-1]
        assert ref in refs.split()
        desc=claim
        qualifier=''
        if status=='Partial':
            desc+=' *'+scope[ident]+'*'
        if ident=='W24':
            desc+=' [Counterexample and audit](W24-AUDIT.md) · [Projection theorem](research/heterotic.md)'
        if ident=='F03':
            desc+=' [Marked theorem](papers/self-dual-semialgebraicity.pdf) · [Projection](papers/projected-flux.pdf)'
        if ident=='F20':
            ref='papers/isolated-hodge.pdf'
        if ident=='F17':
            desc+=' [Counting theorem](papers/rank-two-attractors.pdf)'
        if ident=='F18':
            desc+=' [Descent theorem](papers/charge-descent.pdf)'
        if ident=='F06':
            desc+=' [Four terms](TADPOLE.md) · [Five terms](FIVE-TERM.md) · [Six terms and minimum charge](research/referee-f06.md) · [All supports](research/f06/README.md)'
        if ident=='F07':
            desc+=' [Non-isolation theorem](papers/fermat-curve.pdf)'
        if ident=='E04':
            desc+=' [Derivation](papers/species-slope.pdf) · [Audit and checks](research/e04/README.md)'
        if ident=='D16':
            desc+=' [Proof](papers/finite-towers.pdf) · [Audit and checks](research/d16/README.md)'
        if ident=='D15':
            desc+=' [Proof](papers/orbit-population.pdf) · [Audit and checks](research/d15/README.md)'
        if ident=='D06':
            desc+=' [Derivation](papers/dense-directions.pdf) · [Audit and checks](research/d06/README.md)'
        if ident=='D07':
            desc+=' [Proof](papers/tower-alignment.pdf) · [Hexagon 2612.10240](https://hexagonmath.org/2612.10240) · [Audit and checks](research/d07/README.md)'
        if ident=='D05':
            desc+=' [Proof](papers/tower-scalar.pdf) · [Audit and checks](research/d05/README.md)'
        if ident=='D08':
            desc+=' [Geometric bounds](papers/brane-distance.pdf) · [Audit and checks](research/d08/README.md)'
        if ident=='A03':
            desc+=' [Derivation](papers/domain-wall-symmetry.pdf) · [Audit and checks](research/a03/README.md)'
        if ident=='S12':
            desc+=' [Derivation](papers/discrete-coupling.pdf) · [Audit and checks](research/s12/README.md)'
        if ident=='F13':
            desc+=' [Proof](papers/curve-towers.pdf) · [Audit and checks](research/f13/README.md)'
        if ident=='F12':
            desc+=' [Proof](papers/black-hole-cone.pdf) · [Audit and checks](research/f12/README.md)'
        if ident=='G05':
            desc+=' [Proof](papers/semisimple-duality.pdf) · [Audit and checks](research/g05/README.md)'
        if ident=='G07':
            desc+=' [Proof](papers/minimal-loop.pdf) · [Audit and checks](research/g07/README.md)'
        if ident=='G08':
            if status=='Disproved here (draft)':
                qualifier=' for the specified charge model'
                desc='Seven hypergeometric charge-marked parameter covers, including the sextic, have free fundamental group of infinite rank. The full all-observables conjecture remains open.'
            desc+=' [Proof](papers/marked-moduli.pdf) · [Audit and checks](research/g08/README.md)'
        if ident=='G09':
            desc+=' [Proof](papers/infinite-distance-geodesics.pdf) · [Audit and checks](research/g09/README.md)'
        if ident=='G10':
            desc+=' [Proof](papers/conifold-geodesics.pdf) · [Audit and checks](research/g10/README.md)'
        if ident=='G21':
            desc+=' [G21 III](papers/graviphoton-kummer.pdf) · [Audit and deposit](research/g21-iii-audit.md) · [Certificate](research/g21-iii/) · [Earlier class results](research/g21-extension.md)'
        if ident=='L04':
            desc+=' [Geometric restriction](research/referee-l04.md)'
        if ident=='D19':
            desc+=' [Comparison](NOTES.md#class-s-diameter)'
        tag=renamed.get(status,status)
        register.append(f'| {anchor} | [{name}]({ref}) | **{tag}**{qualifier} | {i}/{f}/{a} | {desc} |')
overview=(root/'overview.md').read_text(encoding='utf-8')
for key,items in [('relations',edges),('counts',totals),('register',register)]:
    assert overview.count('@@'+key)==1
    overview=overview.replace('@@'+key,'\n'.join(items))
assert len(re.findall(r'<a name="[a-z]\d\d"></a>',overview))==len(rows)
write('RESULTS.md',overview)
homepage=(root/'README.template.md').read_text(encoding='utf-8')
assert homepage.count('@@counts')==1
write('README.md',homepage.replace('@@counts','\n'.join(totals)))
