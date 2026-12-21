#!/usr/bin/env python3
"""Exact finite part of W17-INFLOW.md. Use python3 without -O."""
from collections import Counter
from itertools import combinations, product
from check_w24 import S, Y, dot, norm, plus, times, twisted6, e8roots2, lattice2

def fluxes():
    out = []
    for i,j in product(range(3), repeat=2):
        sh = plus(S[0],plus(times(i,S[1]), times(j,S[2])))
        zs = sorted(w for w in twisted6(sh) if not dot(Y,w))
        if i == 1:
            zs = next(t for t in combinations(zs,3) if not any(map(sum,zip(*t))))
        assert len(zs) == 3
        for w in zs:  # w=2X_f
            assert norm(w[:8]) == 16+8*i and norm(w[8:]) == 32-8*i
            assert sum(w[:8]) == 8*(1-i) and sum(w[8:]) == -8*(1-i)
            out.append(w)
    return out

def residues(m):
    return tuple(dot(m,s)%3 for s in S)

def point_test():
    results = Counter()
    for a,b,c in product(range(3),repeat=3):
        rs = []
        for i,j,k in product(range(3),repeat=3):
            weight = (a+b*i+c*j)%3
            if weight:
                # e_G(TD) = 1/weight in units of u^2.
                residue = ((i-1)*weight)%3
                assert (residue*pow(weight,-1,3)-(i-1))%3 == 0
                rs.append(residue)
        u,v = rs.count(1),rs.count(2)
        assert (u-v)%3 == 0
        # Independent minimization by dynamic programming. A lift of cost
        # <=24 exists. In any tie for optimum each coefficient is <=24.
        costs = {0:0}
        for r in rs:
            nxt = {}
            for s,best in costs.items():
                for n in range(-24+r,25,3):
                    if best+abs(n)<=24:
                        nxt[s+n] = min(nxt.get(s+n,25),best+abs(n))
            costs = nxt
        assert costs[0] == u+v+abs(u-v)//3
        results[(u+v,costs[0])] += 1
    assert results == {(0,0):1,(9,12):4,(12,12):18,(18,18):2,(18,24):2}
    print("W24 (nonzero local residues, minimum signed source cost):",sorted(results.items()))

def smooth_test():
    wlist = fluxes()
    roots = sorted({r+(0,)*8 for r in e8roots2()} | {(0,)*8+r for r in e8roots2()})
    gauge = [r for r in roots if not any(dot(r,s)%6 for s in S)]
    simple = [r for r in gauge if next(z for z in r if z)>0]
    assert len(simple)==6 and all(dot(r,s)==0 for r,s in combinations(simple,2))
    assert all(dot(r,w)==0 for r in gauge for w in wlist)
    assert all(sum(r[:8])==sum(r[8:])==0 for r in gauge)
    choices = [(0,)*16]+[r for r in roots if sum(r[:8])==sum(r[8:])==0]
    found = {}
    for r,s in product(choices,repeat=2):
        v = plus(r,s)
        key = residues(v)
        if key in found:
            continue
        l = [dot(v,w)//2 for w in wlist]
        if sum(z**3 for z in l) or sum(sum(w[:8])*z*z for w,z in zip(wlist,l)):
            continue
        # -2 times the orthogonal projection away from unbroken roots.
        # v dot (r/2) is even, v is in 2 Lambda. r here is twice a root.
        m = times(-2,v)
        for t in simple:
            assert dot(v,t)%4==0
            m = plus(m,times(dot(v,t)//4,t))
        assert lattice2(m[:8]) and lattice2(m[8:]) # m/2 in Lambda
        assert residues(m)==key and not any(dot(m,t) for t in gauge)
        assert sum(m[:8])==sum(m[8:])==0
        ls = [dot(m,w)//2 for w in wlist]
        assert ls == [-2*z for z in l] and all(z%2==0 for z in ls)
        assert bool(any(ls))==bool(any(key))
        for z,(i,j,k) in zip(ls, product(range(3), repeat=3)):
            assert (z-key[0]-i*key[1]-j*key[2])%3==0
        # Integrals of a_i, c2, normal square, A_Y^2, A_Y*x, B_Y analogues.
        assert sum(ls)==sum(z**3 for z in ls)==0
        for start in [0,8]:
            ws = [w[start:start+8] for w in wlist]
            assert sum(z*norm(t) for z,t in zip(ls,ws))==0
            assert sum(z*sum(t)**2 for z,t in zip(ls,ws))==0
            assert sum(z*z*sum(t) for z,t in zip(ls,ws))==0
        found[key]=m
        if len(found)==27:
            break
    assert set(found)==set(product(range(3), repeat=3))
    for key in sorted(found):
        print(key,"m =",found[key])
    print("27 even magnetic representatives pass all smooth characteristic-number tests")

def polynomial_test():
    # Identity of homogeneous quadratics by evaluation on basis and pair sums.
    for a,b,z in product(range(2),repeat=3):
        assert (a*a-a*b+b*b)+(-a-b+z)*(-2*a+b+z)==3*a*a-3*a*z+z*z
    print("Rank-one mixed polynomial identity passed")
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("checks require assertions")
    point_test()
    smooth_test()
    polynomial_test()
