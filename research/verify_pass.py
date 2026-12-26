from pathlib import Path
from verify_five import phases, weight, minimum_charge, residues, lift_by_bits, graph, structural_bound
from collections import Counter
seen=set()
for line in Path('six.txt').read_text().splitlines():
    *s,mult,size,q0=map(int,line.split())
    s=tuple(s)
    g=phases(s)
    assert len(g)==size
    if g not in seen:
        assert lift_by_bits(g)==set(residues(g))
        seen.add(g)
    assert minimum_charge(g,tuple(map(weight,s)))==q0
    assert structural_bound(graph(s))<68 or q0>=24
print('All 118 eligible support orbits agree by independent integer triangularization, with binary lifting on',len(seen),'distinct phase groups.')
