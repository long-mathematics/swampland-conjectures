#!/usr/bin/env python3
"""Finite checks for W17-SINGULARITY.md. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from check_w24 import S, Y, dot, norm, plus, times, lattice2, twisted6, e8roots2

def rank(rows):
    a = [list(map(Fraction, r)) for r in rows]
    k = 0
    for j in range(len(a[0])):
        i = next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        v = a[k][j]
        a[k] = [x/v for x in a[k]]
        for i in range(k+1,len(a)):
            v = a[i][j]
            a[i] = [x-v*y for x,y in zip(a[i],a[k])]
        k += 1
    return k

def main():
    for p,weights in [(3,(1,1,1)),(7,(1,2,4))]:
        assert sum(weights)%p == 0
        assert {sgn*w%p for sgn in (-1,1) for w in weights} == set(range(1,p))
        assert (2*((p+1)//2))%p == 1
    print("Both prime tangent representations contain every nonzero real line character; odd-order square roots")

    # Z7 toric crepant resolution: scaled integer rays and star subdivisions.
    rays = [(7,0,0),(0,7,0),(0,0,7),(1,2,4),(2,4,1),(4,1,2)]
    def det(a,b,c):
        return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
    cones=[(0,1,2)]
    for v in (3,4,5):
        nxt=[]
        for t in cones:
            a,b,c=[rays[i] for i in t]
            d=det(a,b,c)
            cs=[Fraction(det(rays[v],b,c),d),Fraction(det(a,rays[v],c),d),Fraction(det(a,b,rays[v]),d)]
            if min(cs)>=0:
                for j in range(3):
                    if cs[j]>0:
                        tt=list(t); tt[j]=v; nxt.append(tuple(tt))
            else:
                nxt.append(t)
        cones=nxt
    assert cones==[(3,1,2),(5,3,2),(0,5,2),(4,1,3),(5,4,3),(0,4,5),(0,1,4)]
    assert all(sum(v)==7 for v in rays)
    assert all(abs(det(*(rays[i] for i in t)))==49 for t in cones)
    print("Z7: seven smooth crepant cones, exact star subdivisions and determinant checks")
    
    # One-plane signed divisors. All affine functions arise; search lifts
    # with |n_f|<=4, sufficient because each minimum exhibited is <=4.
    minima = {}
    for ns in product(range(-4,5),repeat=3):
        if sum(ns):
            continue
        k = tuple(n%3 for n in ns)
        minima[k] = min(minima.get(k,100),sum(map(abs,ns)))
    assert set(minima) == {tuple((a+b*f)%3 for f in range(3)) for a,b in product(range(3),repeat=2)}
    assert Counter(minima.values()) == {0:1,2:6,4:2}
    pts = list(product(range(3),repeat=3))
    vals = {tuple((a+sum(b*f for b,f in zip(bs,pt)))%3 for pt in pts)
            for a in range(3) for bs in product(range(3),repeat=3)}
    assert len(vals)==81 and sum(not any(v) for v in vals)==1
    print("81 affine Z3 characters distinguished by fixed-point weights; costs 0,2,4 verified")

    # Full integral W24 flux certificate. Coordinates 6P are also 2X.
    G = tuple(tuple(dot(a,b) for b in S) for a in S)
    assert G == ((78,0,0),(0,36,0),(0,0,36))
    assert all(G[i][i]//2 % 3==0 for i in range(3))
    roots = {r+(0,)*8 for r in e8roots2()} | {(0,)*8+r for r in e8roots2()}
    surviving = [r for r in roots if all(dot(r,s)%6==0 for s in S)]
    assert len(surviving)==12
    selected=[]
    for i,j in product(range(3),repeat=2):
        sh = plus(S[0],plus(times(i,S[1]),times(j,S[2])))
        zs = [w for w in twisted6(sh) if dot(w,Y)==0]
        assert len(zs)==(9 if i==1 else 3)
        if i==1:
            zs = next(cs for cs in combinations(zs,3)
                      if all(sum(w[k] for w in cs)==0 for k in range(16)))
        for k,w in enumerate(zs):
            assert norm(w)==48 and dot(Y,w)==0
            assert lattice2(w[:8]) and lattice2(w[8:])
            delta = tuple(a-2*b for a,b in zip(w,sh))
            assert all(x%3==0 for x in delta)
            delta = tuple(x//3 for x in delta)
            assert lattice2(delta[:8]) and lattice2(delta[8:])
            assert all(dot(w,r)==0 for r in surviving)
            selected.append(w)
            print("fixed point", (i,j,k), "2X =",w)
    assert len(selected)==27
    assert all(sum(w[k] for w in selected)==0 for k in range(16))
    assert rank(selected)==9
    assert {r for r in roots if all(dot(r,w)==0 for w in selected)} == set(surviving)
    # On E_f, c2(TX)=3-3*3=-6, lambda=6, a=X^2/2=6.
    assert 3-3*3 == -6 and all(Fraction(norm(w),8)==6 for w in selected)
    print("W24: all 27 integral norm-12 lifts, sum zero, rank nine, exactly original roots")
    print("ALL FINITE W17/W24 RESOLUTION CHECKS PASSED")

if __name__ == "__main__":
    main()
