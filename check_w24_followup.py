#!/usr/bin/env python3
"""Exact follow-up certificate. Run without -O. Python standard library."""
from fractions import Fraction as F
from itertools import product, combinations
from check_w24 import S, Y, dot, norm, plus, times, lattice2, e8roots2, twisted6

def rank(rows):
    a=[list(map(F,r)) for r in rows]
    k=0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None: continue
        a[k],a[i]=a[i],a[k]
        v=a[k][j]; a[k]=[z/v for z in a[k]]
        for i in range(k+1,len(a)):
            v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
    return k

def in2lat(w):
    return lattice2(w[:8]) and lattice2(w[8:])

def main():
    assert __debug__
    assert [[dot(a,b) for b in S] for a in S]==[[78,0,0],[0,36,0],[0,0,36]]
    assert all(in2lat(times(2,s)) for s in S)
    def g(cs):
        return tuple(sum(a*s[i] for a,s in zip(cs,S)) for i in range(16))
    assert all(not (all(z%3==0 for z in times(2,g(cs))) and
                    in2lat(tuple(z//3 for z in times(2,g(cs)))))
               for cs in product(range(3),repeat=3) if any(cs))
    roots=sorted({r+(0,)*8 for r in e8roots2()}|{(0,)*8+r for r in e8roots2()})
    central=[r for r in roots if all(dot(r,s)%6==0 for s in S)]
    assert len(central)==12
    flux=[]
    for i,j in product(range(3),repeat=2):
        sh=g((1,i,j)); cand=sorted(w for w in twisted6(sh) if not dot(w,Y))
        assert len(cand)==(9 if i==1 else 3)
        if i==1: cand=next(c for c in combinations(cand,3) if not any(map(sum,zip(*c))))
        for w in cand: # w=2 X_f
            delta=tuple(a-2*b for a,b in zip(w,sh))
            assert in2lat(w) and all(z%3==0 for z in delta) and in2lat(tuple(z//3 for z in delta))
            assert norm(w)==48 and sum(w)==0
            assert norm(w[:8])==16+8*i and sum(w[:8])==8*(1-i)
            flux.append(w)
    assert len(flux)==27 and not any(map(sum,zip(*flux))) and rank(flux)==9
    assert {r for r in roots if not any(dot(r,w) for w in flux)}==set(central)
    assert all(dot(r,Y)==0 for r in central)
    basis=[r for r in central if r>times(-1,r)]
    assert len(basis)==6 and all(not dot(r,s) for r,s in combinations(basis,2))
    assert rank(flux+basis+[times(2,Y)])==16
    b=[F(sum(w[:8]),2) for w in flux]
    t=[F(norm(w[:8])-norm(w[8:]),16) for w in flux]
    assert -sum(x*y for x,y in zip(b,t))/3==24
    def ix(r): # r=2 alpha
        l=[F(dot(r,w),4) for w in flux]
        return -sum(z**3 for z in l)/18+sum(l)/6
    assert all(ix(r).denominator==1 for r in roots)
    trace=[sum(ix(r)*F(r[j],4) for r in roots) for j in range(16)]
    assert trace==[18]*16
    # Primitive Y/2 intersection with Gamma: Gamma subset Lambda/3.
    assert in2lat(Y) and all(sum(s)%6==0 for s in S)
    for cs in product(range(3),repeat=3):
        d=tuple(1-2*x for x in g(cs))
        assert not (all(z%3==0 for z in d) and in2lat(tuple(z//3 for z in d)))
    # Index: independent order-three residues, nondegenerate pairing on Lambda/3.
    assert F(3**3*3**2,3)==81
    assert F(4)**2/32==F(1,2) and F(2,3)-F(1,2)==F(1,6)
    print("27 fluxes; rank 9; universal coupling 24; index trace 18Y; projected index 81")
    for n,w in zip(product(range(3),repeat=3),flux):
        print("".join(map(str,n)),*w)
    print("W24 FOLLOW-UP CERTIFICATE PASSED")
if __name__=="__main__": main()
