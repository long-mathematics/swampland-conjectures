#!/usr/bin/env python3
"""Arithmetic regressions for the two W17 CHL notes. Python 3.10+, no packages.
Independent of the K3 lattice construction. Does not solve for a K3 metric.
"""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import ceil, gcd, lcm


def electric(p):
    # Minimum sum of p section squares of sum a by dynamic programming.
    # Opposite signs cannot improve the minimum when a>=0.
    n = 5*p
    best = [0] + [n*n+1]*n
    for _ in range(p):
        best = [min(best[j-i] + i*i for i in range(j+1)) for j in range(n+1)]
    for a in range(1, n+1):
        A = Q(a*a, p)
        assert best[a] == ceil(A + (Q(p-1, p) if a % p else 0))
        assert (best[a] - 1 <= A) == (a % p in (0, 1, p-1))
    assert best[2] - 1 == 1 > Q(4, p)

    # Enumerate the discriminant form with r=(1,1,0,...).
    z = zr = 0
    for v in product(range(p), repeat=6 if p == 5 else 5):
        a, b, c, d, *t = v
        q = (a*b+c*d+(t[0]*t[1] if p == 5 else -t[0]**2)) % p
        if q == 0:
            z += 1
            zr += (a+b) % p == 0
        assert (q in (0, 1) and (4*q) % p in (0, 1)) == (q == 0)
    # Odd dimension has p^(n-1) zeros. In even dimension add/subtract
    # (p-1)p^(n/2-1) for split/nonsplit form respectively.
    assert (z, zr) == ((3225, 625) if p == 5 else (2401, 301))
    print(f"p={p}: E(2r)=1 > {Q(4,p)}, zeros in D and r-perp = {z}, {zr}")


def projected():
    # For m<=4, passing outside the dual requires 5A-m^2/4<=1, 5B<=4.
    # Inverting the boost gives |l1|<=23/12, |t|<=31/12, |u_i|<=2.
    # Thus |a_i|<1, |b_i|<=16. Search this entire box using scaled integers.
    assert 13*13-5*5 == 12**2 and (Q(23, 12)+2)/4 < 1
    for m in (1, 3, 4):
        for t2, b in product(range(-5, 6), range(-16, 17)):
            if (t2-m) % 2:
                continue
            for b2, b3 in product(range(-16, 17), repeat=2):
                rem = 144*(5*b2**2+b3**2)
                L = (13*b+20*t2)**2 + rem
                D = (5*b+52*t2)**2 + 144*b*b + rem
                bound = 2304*m*m
                if L > 96**2 or D > bound:
                    continue
                assert (bound+L-D) % 96**2 == 0
                # Passing requires right excess zero, i.e. 5d<=1.
                assert bound+L-D > 96**2
    for m, t2, a, b, c, e in [(2,0,0,0,0,0), (5,1,0,0,0,0),
                              (6,-2,1,-7,0,0), (7,5,0,-1,0,0),
                              (8,0,0,0,0,0), (9,1,0,0,1,-14)]:
        assert (t2-m) % 2 == 0
        ell, u, t = 2*a+Q(b,8), 2*a-Q(b,8), Q(t2,2)
        L = ((13*ell+5*t)/12)**2 + (2*c+Q(e,8))**2
        D = ((5*ell+13*t)/12)**2 + u**2 + (2*c-Q(e,8))**2
        d5 = Q(m*m,4) + L - D
        assert d5 == Q(m*m,4)-t*t+a*b+c*e and d5 > 0 and d5 % 5 == 1
        assert D + 5*ceil((d5-1)/5) < Q(m*m,4)
    print("Projected order five: excluded 1,3,4; strict witnesses 2,5,6,7,8,9")


def exchange():
    # Strip kappa^2 and pi from the identities by setting both to 1.
    q = 2
    for T2 in (Q(2,3), Q(1), Q(23,7)):
        T5 = 1/T2
        e2, amp = 4*T2*T2, 4*T5*T5
        assert q/e2 == T5/(2*T2)
        assert amp/2 - 2*q*q/e2 == 0 and 4-Q(36, 9) == 0
    margin = 4*(Q(1,7)-Q(1,1000)) - Q(1,2)
    assert margin > 0
    for s in range(1, 7):
        match = {n for n in range(-700,701) if n % 7 == s and abs(n) >= 4}
        other = {n-j*(1 if n>0 else -1) for n in match for j in (1,2,3)}
        assert len(other) == 3*len(match) and all(m and m%7 != s for m in other)
        for k in range(100):
            slope = Q(1,(s+7*k)**2) - Q(1,(s-7*(k+1))**2)
            assert (7-2*s)*slope > 0
    for gamma in (Q(0), Q(3,4), Q(1), Q(3,2)):
        loss = (2-gamma**2)/4
        assert loss == Q(1,4)+(1-gamma**2)/4 and loss <= Q(1,2)
    # Differentiate -[1/(n+z)+1/(n-z)]/28 twice at 0, R=1, factor pi out.
    N = 200
    curv = sum(-Q(4,28*n**3) for n in range(1,N+1))
    assert -7*curv == sum(Q(1,n**3) for n in range(1,N+1))
    assert Q(120205,100000) < -7*curv+Q(1,2*(N+1)**2)
    assert -7*curv+Q(1,2*N**2) < Q(120206,100000)
    print(f"Localized cancellation exact; four-image margin {float(margin):.6f}; "
          "zero-mode curvature coefficient in (-1.20206,-1.20205)/(7*pi)")


def arithmetic():
    # Enumerate surviving root lines modulo 7*lcm(B_j).
    vals = sorted({Q(a,b) for b in range(1,10) for a in range(1,22)})
    for xs in combinations_with_replacement(vals, 2):
        B = lcm(*(x.denominator for x in xs))
        residues = [(x.numerator*(B//x.denominator)) % (7*B) for x in xs]
        g = gcd(7*B, *residues)
        good = any(x.numerator % 7 != 0 for x in xs)
        assert (g == 1) == good
        surviving = {h % 7 for h in range(7*B)
                     if all((h*y) % (7*B) == 0 for y in residues)}
        assert surviving == ({0} if good else set(range(7)))
        if good:
            # Independent F and S circles, u and the circle monopole.
            assert (7*B//g)*49 == 7**3*B
            assert (7*B//g)**2*49 == 7**4*B*B
    for s, N, sign in product(range(1,7), range(1,201), (-1,1)):
        x = s+Q(sign,7*N)
        assert (7*N*x-sign) % 7 == 0 and x.numerator % 7 != 0
    print("Rational recovery, index and obstruction checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    electric(5)
    electric(7)
    projected()
    exchange()
    arithmetic()
