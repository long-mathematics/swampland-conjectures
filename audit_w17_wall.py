"""Independent check by shifted momenta, free fermions and incidence.
No imports from the direct checker. Run from the repository root.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
import re
assert __debug__
source = Path('papers/w24-resolution.tex').read_text()
S = [tuple(map(int,re.findall(r'-?\d+',row))) for row in
     re.findall(r'S_[012]&=\(([^)]*)\)',source)[:3]]
assert [len(row) for row in S]==[16]*3
F = range(3)
def shifts(p):
    i,j,k=p
    v=tuple(a+b*i+c*j for a,b,c in zip(*S))
    return v[:8], v[8:]
def shortest(s):
    # Doubled vectors x in 2s+6 E8, up to x^2=32. Count by norm.
    counts=Counter()
    for parity in [0,1]:
        states=Counter({(0,0):1})
        for a in s:
            nxt=Counter()
            for u in range(-5,6):
                if (u-2*a-3*parity)%6:
                    continue
                for (n,r),m in states.items():
                    if n+u*u<=32:
                        nxt[n+u*u,(r+(u-2*a)//3)%4]+=m
            states=nxt
        counts.update({n:m for (n,r),m in states.items() if r==0})
    n=min(counts)
    return n, counts[n]
def res(r):
    return r.numerator*pow(r.denominator,-1,3)%3
def centered(r):
    return (r+1)%3-1
def fermion(n,positive):
    # Each pair of conjugate real weights contributes a complex NS fermion.
    # all left E8 shifts included separately through n = 4*min|s+3v|^2
    l_or_r=0 if positive else 1
    weights=[centered(a*l_or_r+b*2) for a,b in product([-1,1],repeat=2)]
    fermion_spin=Q(sum(x*x for x in weights),36)
    return (1 if positive else -1)*(Q(n,72)-fermion_spin)
sites=list(product(F, repeat=3))
spins=Counter()
for p in sites:
    info=[shortest(s) for s in shifts(p)]
    assert info==[[(16,1),(32,9)],[(24,3),(24,3)],[(32,9),(16,1)]][p[0]]
    if p[0]==1:
        continue
    for w,(n,m) in enumerate(info):
        # The left wall contributes +1 to the M5 source, the right -1.
        positive=(w==0)==(p[0]==0)
        spin=fermion(n,positive)
        spins[spin]+=1
        assert res(9*spin)==1 and (6*spin)%1==Q(2,3)
        assert res(9*fermion(n,not positive))==0  # wrong source sign
assert spins=={Q(1,9):18,Q(-7,18):18}
print('Independent shifted shells and NS spin shifts:',spins)
# Affine 2-planes as spans of pairs of vectors, independent of normal labels.
def add(p,v):
    return tuple((x+y)%3 for x,y in zip(p,v))
planes=set()
for u,v in combinations(sites,2):
    span={(tuple((a*x+b*y)%3 for x,y in zip(u,v))) for a,b in product(F,repeat=2)}
    if len(span)==9 and len({z[0] for z in span})>1:
        for p in sites:
            planes.add(frozenset(add(p,z) for z in span))
assert len(planes)==36
# Test against the differences of coordinate units. These are honest
# cocharacters orthogonal to Y, spanning that hyperplane mod 3.
assignments=0
for plane in planes:
    active=[p for p in plane if p[0]!=1]
    ok=Counter()
    for side in product(F[:2],repeat=6):
        assignments+=1
        total=[0]*16
        for p,w in zip(active,side):
            sig=1 if (p[0]==0)==(w==0) else -1
            for k,x in enumerate(shifts(p)[w]):
                total[8*w+k]+=sig*x
        if all((u-total[0])%3==0 for u in total):
            assert all(x%3==0 for x in total)
            ok[sum(side)]+=1
    assert ok=={0:1,3:2,6:1}
print('Y-neutral probes:',assignments,'assignments, 144 passes')
# Ordinary wall-only anomaly variations, including a deliberately erroneous
# change in the tensor source without changing the worldsheet anomaly.
for t in (-1,0,1):
    solutions=set()
    for delta in F:
        q=-(t+delta)
        if (2*t*q+q*q)%3==0:
            solutions.add(delta)
    assert solutions=={t%3,(-t)%3}
# Coefficients in shifted cosets and labels modulo 3 imply the same obstruction
# for all integer lifts. Test paired stacks by summing single-string anomalies
# with the pairwise intersection (relative sign at opposite walls).
for i in F:
    for a,b in product(range(8),repeat=2):
        if (a-b+i-1)%3:
            continue
        def unit(w):
            n=shortest(shifts((i,0,0))[w])[0]
            return res(9*fermion(n,True))
        pair=a*(a-1)//2+b*(b-1)//2-a*b
        assert (a*unit(0)+b*unit(1)+pair)%3==int(i!=1)
print('Sign mutation, background shift and pairwise-intersection tests passed')
# Bar complex for C3. The evaluation on sum_r [1|r|1] detects the class.
def coc(a,b,c):
    return a*((b+c)//3)
for a,b,c,d in product(F,repeat=4):
    defect=(coc(b,c,d)-coc((a+b)%3,c,d)+coc(a,(b+c)%3,d)
            -coc(a,b,(c+d)%3)+coc(a,b,c))
    assert defect==3*((a+b)//3)*((c+d)//3)
assert sum(coc(1,r,1) for r in F)%3==1
print('Bar cocycle: 81 differentials and generator cycle passed')
