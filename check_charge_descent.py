#!/usr/bin/env python3
"""Exact checks for 'Integral charge descent for rank-two attractors'.

Model: X = S x E, S a singular K3 surface with T_S of Gram m[[2a,b],[b,2c]],
E = C/(Z + tau Z) with tau a root of A t^2 + B t + C, both of discriminant D.
Gamma = H^3(X,Z) cap (H^{3,0}+H^{0,3}) lies in T_S (x) H^1(E).  A charge is
p(x)e + q(x)e'; Q = p.q' - q.p'; Moore's Delta = (p.q)^2 - p^2 q^2.

Checks, in exact rational arithmetic:
 (1) Paper II, Section 6 table: min|Delta| = 20/80/80, 23/92/23, 47/188/423.
 (2) For every pair of form classes (and m = 1,2,3) the covolume d = |Q(e,f)|
     equals m|D|: it does not see the ideal classes (Theorem 1).
 (3) Proposition 4: |Delta(gamma)|*|D|/d^2 = N(lambda)^2/N(a)^2 where
     N(lambda)/N(a) is a primitive positive binary form of discriminant D.
"""
from fractions import Fraction as Fr
from math import gcd, isqrt
import itertools

def lattice_span_basis(rows):
    """Integer rows in Z^2 -> a basis of their Z-span."""
    rows = [list(r) for r in rows if any(r)]
    basis = []
    for col in (0, 1):
        while sum(1 for r in rows if r[col]) > 1:
            rows.sort(key=lambda r: abs(r[col]) if r[col] else float('inf'))
            p = rows[0]
            rows = [p] + [[r[i] - (r[col] // p[col]) * p[i] for i in (0, 1)] if r[col] else r
                          for r in rows[1:]]
            rows = [r for r in rows if any(r)]
        piv = [r for r in rows if r[col]]
        if piv:
            basis.append(piv[0]); rows = [r for r in rows if r is not piv[0]]
    assert len(basis) == 2
    return basis

def charge_lattice(D, form_S, form_E, m=1):
    a, b, c = form_S; A, B, C = form_E
    assert b*b - 4*a*c == D and B*B - 4*A*C == D
    mul = lambda u, v: (u[0]*v[0] + u[1]*v[1]*D, u[0]*v[1] + u[1]*v[0])  # x + y sqrt(D)
    tau0 = (Fr(-b, 2*a), Fr(1, 2*a)); tau = (Fr(-B, 2*A), Fr(1, 2*A)); one = (Fr(1), Fr(0))
    coef = [tau0, one, mul(tau0, tau), tau]          # Omega in basis t1e, t2e, t1e', t2e'
    rows = [(2*u[0], 2*u[1]*D) for u in coef]        # 2 Re(z u) for z = x + y sqrt(D)
    den = 1
    for r in rows:
        for t in r: den = den * t.denominator // gcd(den, t.denominator)
    R = [[Fr(t, den) for t in r] for r in lattice_span_basis([[int(t*den) for t in r] for r in rows])]
    det = R[0][0]*R[1][1] - R[0][1]*R[1][0]
    inv = [[R[1][1]/det, -R[0][1]/det], [-R[1][0]/det, R[0][0]/det]]
    gam = [(inv[0][j], inv[1][j]) for j in (0, 1)]   # dual basis: Gamma = {z : 2Re(z u_i) in Z}
    G = [[2*m*a, m*b], [m*b, 2*m*c]]
    dot = lambda p, q: sum(p[i]*G[i][j]*q[j] for i in (0, 1) for j in (0, 1))
    def pq(z):
        v = [2*(z[0]*u[0] + z[1]*u[1]*D) for u in coef]
        assert all(t.denominator == 1 for t in v)
        return (v[0], v[1]), (v[2], v[3])
    def Q(z, w):
        (p, q), (P, Qv) = pq(z), pq(w); return dot(p, Qv) - dot(q, P)
    def Delta(z):
        p, q = pq(z); return dot(p, q)**2 - dot(p, p)*dot(q, q)
    comb = lambda i, j: (i*gam[0][0] + j*gam[1][0], i*gam[0][1] + j*gam[1][1])
    return abs(Q(*gam)), Delta, comb

def reduced_forms(D):
    out, a = [], 1
    while 3*a*a <= -D:
        for b in range(-a + 1, a + 1):
            if (b*b - D) % (4*a) == 0:
                c = (b*b - D)//(4*a)
                if c >= a and gcd(gcd(a, abs(b)), c) == 1 and not (b < 0 and a == c):
                    out.append((a, b, c))
        a += 1
    return out

def fsqrt(x):
    n, d = x.numerator, x.denominator
    rn, rd = isqrt(n), isqrt(d)
    assert rn*rn == n and rd*rd == d, x
    return Fr(rn, rd)

def check_pair(D, fs, fe, m, box=8):
    d, Delta, comb = charge_lattice(D, fs, fe, m)
    g = lambda i, j: fsqrt(abs(Delta(comb(i, j))) * abs(D) / d**2)
    A0, C0 = g(1, 0), g(0, 1); B0 = g(1, 1) - A0 - C0
    if B0.denominator != 1 or abs(B0*B0 - 4*A0*C0 - D) != 0:  # sign of B ambiguous: try (1,-1)
        B0 = A0 + C0 - g(1, -1)
    form = (A0, B0, C0)
    assert all(t.denominator == 1 for t in form) and B0*B0 - 4*A0*C0 == D
    assert gcd(gcd(int(A0), abs(int(B0))), int(C0)) == 1
    for i, j in itertools.product(range(-box, box + 1), repeat=2):
        if (i, j) == (0, 0): continue
        val = A0*i*i + B0*i*j + C0*j*j
        assert abs(Delta(comb(i, j))) * abs(D) == (d*val)**2
    return d, form, reduce_form(*map(int, form))[0]

def reduce_form(a, b, c):
    """Gauss reduction of a positive definite form; returns the reduced (a,b,c)."""
    while True:
        if c < a: a, b, c = c, -b, a
        k = (a - b) // (2*a)           # bring b into (-a, a]
        b, c = b + 2*k*a, a*k*k + b*k + c
        if c >= a: return a, b, c

if __name__ == "__main__":
    print("(1) Paper II, Section 6 (classes of p^2 on S and p on E as in Paper II, Theorem 4.1)")
    table = [(-20, (1,0,5), (1,0,5), "original"), (-20, (1,0,5), (2,2,3), "conjugate"),
             (-23, (1,1,6), (1,1,6), "original"), (-23, (1,1,6), (2,1,3), "E alone"),
             (-23, (2,-1,3), (2,1,3), "both factors"),
             (-47, (1,1,12), (1,1,12), "original"), (-47, (1,1,12), (2,1,6), "E alone"),
             (-47, (3,-1,4), (2,1,6), "both factors")]
    for D, fs, fe, lab in table:
        d, form, mn = check_pair(D, fs, fe, 1)
        print(f"  D={D}: {lab:13s} d = {d}   min|Delta| = {abs(D)*mn*mn}   class min = {mn}")
    print("(2)+(3) all pairs of reduced forms, m = 1, 2, 3")
    total = 0
    for D in [-3,-4,-7,-8,-15,-20,-23,-24,-31,-39,-47,-56,-71,-84,-87,-95,-104,-119]:
        F = reduced_forms(D); spectra = set()
        for m in (1, 2, 3):
            for fs in F:
                for fe in F:
                    d, form, mn = check_pair(D, fs, fe, m)
                    assert d == m*abs(D)
                    spectra.add(mn); total += 1
        print(f"  D={D:4}: h={len(F)}, d = m|D| always; reduced-form minima seen: {sorted(spectra)}")
    print(f"OK: {total} lattices; d independent of the ideal classes; Proposition 4 verified on each.")
