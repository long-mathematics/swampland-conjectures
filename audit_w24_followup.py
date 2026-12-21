#!/usr/bin/env python3
"""Independent reconstruction: alternate E8 Weyl and residue-DP enumeration."""
from fractions import Fraction as F
from itertools import combinations, product
import audit_w24_independent as a

def main():
    assert __debug__
    roots={r+a.Z for r in a.e8roots()}|{a.Z+r for r in a.e8roots()}
    roots={tuple(F(x,2) for x in r) for r in roots}
    X=[]
    for i,j in product(range(3),repeat=2):
        sh=tuple(x+i*y+j*z for x,y,z in zip(*a.S))
        d1,A=a.block_min(sh[:8]); d2,B=a.block_min(sh[8:])
        assert d1+d2==48
        ws=sorted(u+v for u,v in product(A,B) if sum(u+v)==0)
        if len(ws)>3:ws=min(t for t in combinations(ws,3) if not any(map(sum,zip(*t))))
        assert len(ws)==3
        X.extend(tuple(F(w,2) for w in u) for u in ws)
    def inner(u,v):return sum(x*y for x,y in zip(u,v))
    c=[tuple(-v/3 for v in u) for u in zip(*X)]
    def cup(u,v,w):return 9*sum(x*y*z for x,y,z in zip(u,v,w))
    def c2(u):return -6*sum(u)
    assert len(X)==27 and not any(map(sum,c))
    cols=[]
    for x in X:
        r=list(x)
        for p,v in cols:
            t=r[p];r=[i-t*j for i,j in zip(r,v)]
        if any(r):
            p=next(i for i,x in enumerate(r) if x)
            cols.append((p,[x/r[p] for x in r]))
    assert len(cols)==9
    central={r for r in roots if all(inner(r,sh)%3==0 for sh in a.S)}
    assert {r for r in roots if all(inner(r,x)==0 for x in X)}==central
    assert len(central)==12 and not any(map(sum,X))
    left=tuple(map(sum,zip(*c[:8])));right=tuple(map(sum,zip(*c[8:])))
    assert not any(x+y for x,y in zip(left,right))
    U=(sum(cup(left,u,u) for u in c[:8])-sum(cup(left,u,u) for u in c[8:]))/4
    assert U==24
    trace=[F(0)]*16
    for r in roots:
        d=tuple(inner(r,x) for x in zip(*c))
        I=cup(d,d,d)/6+c2(d)/12
        assert I.denominator==1
        trace=[x+I*y/2 for x,y in zip(trace,r)]
    assert trace==[18]*16
    # Independent proof of lattice index: check order-three independence by
    # pairing all 480 roots, which generate the unimodular gauge lattice.
    imgs={tuple(int(inner(r,s))%3 for s in a.S) for r in roots}
    sp={(0,0,0)}
    for v in imgs: sp|={tuple((x+k*y)%3 for x,y in zip(u,v)) for u in sp for k in (1,2)}
    assert len(sp)==27
    # A vector Y/6 in Gamma would pair with every root in the kernel of
    # all three shift functionals integrally. Independently use the full
    # basis of E8 and solve its pairing congruences in all 27 cosets.
    for v in product(range(3),repeat=3):
        z=tuple(F(1,2)-sum(k*s[i] for k,s in zip(v,a.S)) for i in range(16))
        assert any(inner(z,tuple(F(x,2) for x in r))%3 for r in
                   [r+a.Z for r in a.simple]+[a.Z+r for r in a.simple])
    print("Independent Weyl/DP, rational triple intersections, universal coupling, index and lattice checks PASS")

if __name__=="__main__":main()

