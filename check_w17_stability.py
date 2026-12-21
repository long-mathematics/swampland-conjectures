#!/usr/bin/env python3
"""Exact checks for W17-STABILITY.md (standard library only)."""
from fractions import Fraction as F
from itertools import product
from check_w24 import S, e8roots2, dot, norm, plus, times, shifted_block6
from check_w17_endpoints import res

ip = lambda a, b: sum(x*y for x, y in zip(a, b))

def minmass(h, s, t, K=5):
    """Lightest alpha' m^2/4 in winding class s, k in (1/3+Z)^2, B=0."""
    best = None
    for w in product(range(-K, K+1), repeat=2):
        if (w[0]+w[1]-s) % 3: continue
        g = t*(w[0]**2+w[1]**2-w[0]*w[1])
        for n in product(range(-K, K+1), repeat=2):
            k = (F(1, 3)+n[0], F(1, 3)+n[1])
            kk = F(4, 3)/t*(k[0]**2+k[1]**2+k[0]*k[1]); kw = k[0]*w[0]+k[1]*w[1]
            D = 1-h-kw                          # N_L - N_R
            if D.denominator != 1: continue
            m = h-1+max(0, int(D))+((kk+g)/2+kw)/2
            if best is None or m < best: best = m
    return best

def closed(h, t): return (h-1)/2+(t+F(4, 9)/t)/4

def main():
    # 1. Violating sites. Reece-Rudelius T4/Z3 SU(3) fundamental, winding 2.
    W = [F(x, 3) for x in (0, 0, 1, 1, 2, 0, 0, 0)]
    q = [F(x, 3) for x in (0, 0, 2, -1, 1, 0, 0, 0)]
    p0 = [a-2*b for a, b in zip(q, W)]
    assert all(x.denominator == 1 for x in p0) and sum(p0) % 2 == 0
    assert (-ip(p0, W)-ip(W, W)) % 1 == F(1, 3) and ip(q, q) == F(2, 3)
    # W24, one minimal charge in each one-plane winding coset, neutral under Y.
    data = [(F(1, 3), 2, "Reece-Rudelius")]
    for j, P6 in ((1, (-4,-2,0,0,0,0,-2,0,-1,1,1,3,1,-1,1,3)), (2, (0,0,-2,0,0,-2,0,4,-1,-3,3,1,-1,1,1,-1))):
        P = [F(x, 6) for x in P6]; Wv = [F(x, 3) for x in S[j]]; Wo = [F(x, 3) for x in S[3-j]]
        pp = [a-b for a, b in zip(P, Wv)]
        assert all(sum(b[i]*2 for i in range(8)) % 4 == 0 and len({(2*x) % 2 for x in b}) == 1
                   for b in (pp[:8], pp[8:])) and all((2*x).denominator == 1 for x in pp)
        assert (-ip(pp, Wv)-ip(Wv, Wv)/2) % 1 == F(1, 3) and ip(pp, Wo).denominator == 1
        assert sum(P) == 0 and ip(P, P) == F(4, 3)
        data.append((F(2, 3), 1, "W24 plane %d" % j))
    for h, s, name in data:
        for t in (F(1, 12), F(1, 6), F(1, 5), F(2, 3), F(1), F(2), F(12, 5), F(5, 2), F(3), F(19, 6), F(13, 4), F(4)):
            m = minmass(h, s, t); assert m >= closed(h, t)
            if t >= 2 or t <= F(1, 5): assert m == closed(h, t)
            assert (m > h) == (t+F(4, 9)/t > 2*h+2)
        print(name, ": P^2 =", 2*h, "; violated exactly when t+4/(9t) >", 2*h+2, "on the tested grid")
    # Roots: t^2-(2h+2)t+4/9=0; RR (4+-2sqrt3)/3, W24 (5+-sqrt21)/3.
    assert (F(8, 3)**2-F(16, 9)) == F(4*12, 9) and (F(10, 3)**2-F(16, 9)) == F(4*21, 9)
    for s in product(range(3), repeat=2):
        if s == (0, 0): continue
        sh = plus(times(s[0], S[1]), times(s[1], S[2]))
        assert sum(min(map(norm, shifted_block6(b, 48))) for b in (sh[:8], sh[8:])) == 48
    print("All 8 nonzero W24 winding cosets have minimum P^2 = 4/3")

    # 2. Reduction of every class with a nontrivial Wilson character.
    R = [r+(0,)*8 for r in e8roots2()]+[(0,)*8+r for r in e8roots2()]
    cls = {res(r, S) for r in R}
    wil = [c for c in cls if c[1] or c[2]]
    assert len(wil) == 24
    for c in wil:
        a = c[1:]
        assert any(x*u-y*z == 1 and (x-a[0]) % 3 == 0 and (y-a[1]) % 3 == 0
                   for x, y, z, u in product(range(-2, 3), repeat=4))
        ph = [(c[0]+c[1]*i+c[2]*j) % 3 for i, j in product(range(3), repeat=2)]
        assert sorted(ph) == [0]*3+[1]*3+[2]*3
    print("24 of 26 nonzero W24 classes reduce to the one-plane SU(2) problem")
    # 3. A class with trivial Wilson character pairs integrally with all winding sites.
    assert {c for c in cls if any(c)}-set(wil) == {(1, 0, 0), (2, 0, 0)}
    # Reece-Rudelius model: roots in all six classes with nontrivial Wilson character.
    V, w = (1, -1, 0, 0, 0, 0, 0, 0), (0, 0, 1, 1, 2, 0, 0, 0)
    rr = {((dot(r, V)//2) % 3, (dot(r, w)//2) % 3) for r in e8roots2()}
    assert len(rr) == 9
    print("Reece-Rudelius: all six Wilson-nontrivial classes contain a root and reduce as well")
    # Candidate tensor class (a1-a2)/2 at the fixed points n of the Wilson plane,
    # Reece-Rudelius model: a2 = 0 and a1 = 9 V_n^2/2 = 1+3n^2, so (a1-a2)/2 = 2 mod 3.
    for n in range(3):
        a1 = sum((x+n*y)**2 for x, y in zip(V, w))//2
        assert a1 == 1+3*n*n and (a1*2) % 3 == 2      # 1/2 = 2 mod 3
    print("Reece-Rudelius: candidate tensor class is nonzero at every fixed point")
    # 4. Orientation average of the dipole factor |u|^2-4|u.R|^2 for u in the R-plane.
    assert 1-4*F(1, 2) == -1
    print("ALL W17 STABILITY CHECKS PASSED")

if __name__ == "__main__": main()
