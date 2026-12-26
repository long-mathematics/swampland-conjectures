"""Exact rank filter using the repository code at e2178d14. Run in repo root or set PYTHONPATH."""
from verify_five import graph, peel, structural_bound, exact_rank, weight, phases, minimum_charge, lifts, label
from collections import Counter
from fractions import Fraction
from pathlib import Path
counts,top,ranks=Counter(),Counter(),Counter()
survived=[]
for line in Path("six.txt").read_text().splitlines():
    *s,orb,size,q0=map(int,line.split())
    s=tuple(s)
    graph0=graph(s)
    R=structural_bound(graph0)
    counts[q0]+=1
    top[q0]=max(top[q0],R)
    if 5*R<=17*q0:continue
    g=phases(s)
    w=tuple(map(weight,s))
    assert len(g)==size and minimum_charge(g,w)==q0
    saved,core=peel(graph(s))
    n=best=0
    for q,u in lifts(g,w,(5*R-1)//17):
        assert q.denominator==1
        r=saved+exact_rank(core,s,u)
        if not n or r>best:assert exact_rank(graph0,s,u)==r
        assert 5*r<=17*q and r<=R, (s,q,u,r)
        n+=1
        best=max(best,r)
        ranks[int(q),r]+=1
    assert n>0
    survived.append((tuple(label(i) for i in s),q0,R,best,n))
    print(survived[-1],flush=True)
print('Six-term minimum charges:',sorted(counts.items()))
print('Maximum matching sizes by minimum charge:',sorted(top.items()))
print('Orbits requiring rank checks:',len(survived))
print('Vectors requiring rank checks:',sorted(ranks.items()))
