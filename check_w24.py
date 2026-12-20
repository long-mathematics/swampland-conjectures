#!/usr/bin/env python3
"""Exact, standard-library-only certificate for a heterotic Z3 embedding.
Coordinates for weights are 6p; for roots, 2r.
References for spectrum rules: Giedt, hep-ph/0204315, eqs. (2.151)-(2.153),
(2.173)-(2.175), (2.180), (2.185), and section 3.3, eqs. (3.9)-(3.10).
"""
from itertools import product, combinations
from collections import Counter
from math import isqrt
from fractions import Fraction

S = (
    (2,2,-2,2,2,0,2,2, 5,0,2,0,-3,-2,2,-2),
    (-2,2,0,0,0,0,2,0, -2,2,2,0,2,-2,2,0),
    (0,0,2,0,0,2,0,2, -2,0,0,2,-2,2,2,-2),
)
Y = (1,)*16

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def norm(x): return dot(x,x)
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def times(n,x): return tuple(n*a for a in x)
def lattice2(x): # x is twice a lattice vector in one E8
    return len(x)==8 and len({a%2 for a in x})==1 and sum(x)%4==0
def e8roots2():
    out=set()
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;out.add(tuple(v))
    for v in product((-1,1),repeat=8):
        if lattice2(v):out.add(v)
    assert len(out)==240 and all(norm(v)==8 and lattice2(v) for v in out)
    return out
def shifted_block6(s,bound):
    """Enumerate all 6p, p in E8+s/3. Uses coordinate congruences
       mod 6, not the lattice-shell database used for discovery."""
    out=[]
    lim=isqrt(bound)
    for par in (0,1):
        coords=[tuple(a for a in range(-lim,lim+1) if (a-2*k-3*par)%6==0) for k in s]
        for z in product(*coords):
            if norm(z)>bound:continue
            b=tuple((x-2*k)//3 for x,k in zip(z,s))
            if lattice2(b):out.append(z)
    assert len(out)==len(set(out))
    return out
def twisted6(s):
    a=shifted_block6(s[:8],48); b=shifted_block6(s[8:],48)
    return sorted(x+y for x in a for y in b if norm(x)+norm(y) in (0,24,48))

def main():
    assert all(lattice2(times(2,s[:8])) and lattice2(times(2,s[8:])) for s in S)
    assert all(dot(Y,s)%3==0 for s in S)
    G=tuple(tuple(dot(a,b) for b in S) for a in S)
    assert G==((78,0,0),(0,36,0),(0,0,36))
    # Geometrical twist (1,1,-2)/3 has norm^2=2/3.
    assert (G[0][0]-6)%18==0
    assert all(G[i][j]%18==0 for i,j in product(range(3),repeat=2) if (i,j)!=(0,0))
    # Linear independence modulo 3E8 x 3E8, so shifts really order 3.
    residues={tuple(sum(c*s[i] for c,s in zip(cs,S))%3 for i in range(16)) for cs in product(range(3),repeat=3)}
    assert len(residues)==27
    roots=sorted({r+(0,)*8 for r in e8roots2()}|{(0,)*8+r for r in e8roots2()})
    assert len(roots)==480
    # Regression against Aldazabal--Ibanez, arXiv:1804.07322, (2.5)--(2.6).
    ref=(1,1,1,1,2,0,0,0,2,0,0,0,0,0,0,0)
    ref_u=[times(3,r) for r in roots if dot(r,ref)%6==2]
    ref_t=twisted6(ref)
    assert Counter(Fraction(w[8],6) for w in ref_u)=={
        0:84,Fraction(1,2):64,-1:14}
    assert Counter((norm(w),Fraction(w[8],6)) for w in ref_t)=={
        (48,Fraction(2,3)):9}
    print("Regression: published example (2.5)--(2.6) reproduced.")
    # r_phys = r/2, V=S[0]/3, etc.; P dot V=(r dot S)/6.
    gauge=[r for r in roots if all(dot(r,s)%6==0 for s in S)]
    u=[times(3,r) for r in roots if dot(r,S[0])%6==2 and all(dot(r,s)%6==0 for s in S[1:])]
    a=[r for r in gauge if next(c for c in r if c)!=0 and next(c for c in r if c)>0]
    assert len(gauge)==12 and len(a)==6 and all(dot(x,y)==0 for x,y in combinations(a,2))
    assert all(dot(r,Y)==0 for r in gauge)
    print("Embedding Gram matrix:", G)
    print("Gauge algebra: su(2)^6 + u(1)^10")
    print("Simple roots (doubled):")
    for r in a: print(r)
    print("Untwisted per complex plane:",Counter(dot(w,Y)//6 for w in u))
    assert len(u)==18 and Counter(dot(w,Y)//6 for w in u)=={0:6,2:12}
    allw=Counter()
    sectors=[("U", u)]
    for w in u: allw[w]+=3
    print("Twisted per fixed point (n1,n2; 6p squared norm; Q):")
    for n1,n2 in product(range(3),repeat=2):
        sh=plus(S[0],plus(times(n1,S[1]),times(n2,S[2])))
        # Independently verify the minimum-norm block table in the manuscript.
        expected_blocks=(
            ((16,{8:1}),(32,{-8:3,4:6})),
            ((24,{0:3}),(24,{0:3})),
            ((32,{-8:3,4:6}),(16,{8:1})),
        )[n1]
        for block,(minimum,counts) in zip((sh[:8],sh[8:]),expected_blocks):
            zs=shifted_block6(block,48)
            assert min(map(norm,zs))==minimum
            assert Counter(sum(z) for z in zs if norm(z)==minimum)==counts
        ms=twisted6(sh)
        assert len(ms)==9 and all(norm(w)==48 for w in ms)
        counts=Counter(dot(w,Y)//6 for w in ms)
        assert counts==({0:9} if n1==1 else {0:3,2:6})
        print(n1,n2,sorted(Counter((norm(w),dot(w,Y)//6) for w in ms).items()))
        sectors.append(((n1,n2),ms))
        for w in ms:
            assert dot(w,Y)%6==0
            allw[w]+=3 # zero Wilson line in third A2 factor
    # These are multiplicities of individual gauge weights, not irreducible multiplets.
    assert all(dot(w,Y) in (0,12) for w in allw)
    hist=Counter()
    for w,m in allw.items():hist[dot(w,Y)//6]+=m
    assert hist=={0:153,2:144}
    T=tuple(sum(m*w[i] for w,m in allw.items()) for i in range(16))
    assert T==times(108,Y)
    # Full mixed/cubic Cartan-GS universality, in 6p units:
    # sum m*(6p)_i*(6p)_j*(6p)_k = 3*(delta_ij T_k+delta_ik T_j+delta_jk T_i)
    for i,j,k in product(range(16),repeat=3):
        lhs=sum(m*w[i]*w[j]*w[k] for w,m in allw.items())
        rhs=3*((i==j)*T[k]+(i==k)*T[j]+(j==k)*T[i])
        assert lhs==rhs,(i,j,k,lhs,rhs)
    print("All charged-weight multiplicities:", sorted(hist.items()))
    print("Tr Q = 288, Tr Q^3 = 1152, k_Q = 32")
    print("Full 16-dimensional Cartan cubic universality verified.")
    # Verify all charged doublet species, and a purely anomalous product of
    # invariants. Neutral here means Q-neutral, not neutral under all U(1)s.
    doublet_count = [0]*6
    bilinear_sum6 = (0,)*16
    pair_count=0
    for sector,weights in sectors:
        remaining=set(weights)
        while remaining:
            w=min(remaining);remaining.remove(w)
            ds=tuple(dot(w,r)//12 for r in a)
            assert all(dot(w,r)%12==0 for r in a)
            if dot(w,Y)==0:
                assert not any(ds)
                assert not any(plus(w,times(3,r)) in weights for r in gauge)
                continue
            assert sum(abs(d) for d in ds)==1
            j=next(i for i,d in enumerate(ds) if d)
            other=plus(w,times(-3*ds[j],a[j]))
            assert other in remaining and dot(other,Y)==12
            remaining.remove(other)
            pair={w,other}
            assert all(plus(v,times(3,r)) not in weights or plus(v,times(3,r)) in pair for v in pair for r in gauge)
            bilinear_sum6=plus(bilinear_sum6,plus(w,other))
            pair_count+=1
            doublet_count[j]+=3
    assert pair_count==24 and doublet_count==[12]*6
    assert bilinear_sum6==times(36,Y)
    print("Each SU(2) has 12 Q=2 doublets; all 153 Q=0 weights are H singlets.")
    print("Product of one bilinear for each of the 24 species has charge vector 6Y, Q=96.")
    # Verify one positive-charge SU(2) doublet, its only two weights,
    # with both occurring in the untwisted matter sector of each plane.
    for w in u:
        if dot(w,Y)!=12:continue
        dw=tuple(dot(w,r)//12 for r in a)
        assert all(dot(w,r)%12==0 for r in a)
        if sum(abs(d) for d in dw)!=1:continue
        j=next(j for j,d in enumerate(dw) if d)
        other=plus(w,times(-3*dw[j],a[j]))
        if other in u:
            # Other roots do not connect to additional weights, each level unchanged.
            orbit={w,other}
            for v in orbit:
                for r in gauge:
                    assert plus(v,times(3,r)) not in u or plus(v,times(3,r)) in orbit
            print("Witness doublet, 6p coordinates:",w,other)
            print("Dynkin weights under six simple roots:",dw,tuple(dot(other,r)//12 for r in a))
            print("Two untwisted planes give two independent copies: epsilon contraction has Q=4.")
            break
    else: raise AssertionError("witness not found")
    print("ALL EXACT CHECKS PASSED")

if __name__=="__main__":main()
