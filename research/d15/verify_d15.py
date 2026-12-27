#!/usr/bin/env python3
"""Checks for papers/orbit-population.pdf (catalog entry D15).  Needs sympy.

1. Cubic forms with h11 = 2, 3: the class beta of Theorem 1, its orbit, and its place in the weight filtration.
2. K3 surfaces: orbits of Mukai vectors with v^2 < -2 and v^2 >= -2, and the index of 1/eta^24.
"""
import itertools
import sympy as sp

# (cubic form, generators of the nef cone are the coordinate directions)
MODELS = {
    'P2xP2[3,3]': {(0, 0, 1): 3, (0, 1, 1): 3},
    'P(1,1,2,2,2)[8]': {(0, 0, 0): 8, (0, 0, 1): 4},
    'P(1,1,1,6,9)[18]': {(0, 0, 0): 9, (0, 0, 1): 3, (0, 1, 1): 1},
    'elliptic over F0': {(0, 0, 0): 8, (0, 0, 1): 2, (0, 0, 2): 2, (0, 1, 2): 1},
}
for name, k in MODELS.items():
    h = 1 + max(max(i) for i in k); dim = 2*h + 2
    kap = lambda *i: k.get(tuple(sorted(i)), 0)
    def N(i):
        M = sp.zeros(dim); M[1+i, 0] = 1
        for j, l in itertools.product(range(h), repeat=2): M[1+h+l, 1+j] = kap(i, j, l)
        M[dim-1, 1+h+i] = 1
        return M
    L = [2] + [1]*(h-1)                                        # an ample class
    NL = sum((L[i]*N(i) for i in range(h)), sp.zeros(dim))
    assert NL**3 != sp.zeros(dim) and NL**4 == sp.zeros(dim)   # d = 3
    beta = [1, -1] + [0]*(h-2)                                 # H1.beta = 1, H2.beta = -1: neither beta nor -beta is effective
    Lb = sum(a*b for a, b in zip(L, beta)); assert Lb == 1
    q = sp.Matrix([0]*(1+h) + beta + [0])
    T = sp.eye(dim) + NL + NL**2/2 + NL**3/6
    orbit = [tuple(T**m*q) for m in range(-6, 7)]
    assert len(set(orbit)) == 13 and all(o[:-1] == tuple(q)[:-1] for o in orbit)
    assert [o[-1] - q[-1] for o in orbit] == [m*Lb for m in range(-6, 7)]
    im2, im3 = NL**2, NL**3                                    # W_0 = im N^3, W_2 = im N^2 + ker N cap im N
    W2 = sp.Matrix.hstack(im2, *[NL*v for v in (NL**2).nullspace()])
    assert sp.Matrix.hstack(W2, q).rank() == W2.rank()         # light charge
    assert NL*q != sp.zeros(dim, 1) and im3.rank() == 1        # infinite orbit modulo type II charges
    a0 = sp.Matrix([1] + [0]*(dim-1)); seed = NL**2*a0         # distinguished seed: curve class L^2, orbit step L^3
    LL = [sum(L[i]*L[j]*kap(i, j, l) for i in range(h) for j in range(h)) for l in range(h)]
    assert list(seed) == [0]*(1+h) + LL + [0] and min(LL) > 0
    assert (NL*seed)[dim-1] == sum(a*b for a, b in zip(L, LL)) == (NL**3*a0)[dim-1] > 0
    print(f"{name}: L.beta = {Lb}, orbit (beta, n + m), light, no effective representative")

# ---- K3: v = (r, D, s), v^2 = D^2 - 2 r s, tensor by a line bundle of degree 2g-2 = Lsq ----
def eta24(n):                                                  # coefficients of 1/eta^24 = q^-1 prod (1-q^k)^-24
    c = [1] + [0]*n
    for k in range(1, n+1):
        for _ in range(24):
            for j in range(k, n+1): c[j] += c[j-k]
    return c
c = eta24(12); assert c[:5] == [1, 24, 324, 3200, 25650]
index = lambda vv: c[vv//2 + 1] if vv >= -2 else 0
for Lsq in (2, 4, 6):
    tensor = lambda v, m: (v[0], v[1] + m*v[0], v[2] + m*v[1]*Lsq + sp.Rational(m*m*Lsq, 2)*v[0])   # D = d L
    sq = lambda v: Lsq*v[1]**2 - 2*v[0]*v[2]
    for v, populated in (((1, 0, 3), False), ((1, 0, 1), True), ((1, 0, -2), True), ((0, 1, 5), True)):
        orb = [tensor(v, m) for m in range(-8, 9)]
        assert len(set(orb)) == 17 and {sq(o) for o in orb} == {sq(v)}
        assert (index(int(sq(v))) > 0) == populated == (sq(v) >= -2)
print('K3: v^2 is constant on orbits; index zero exactly for v^2 < -2;', 'indices', [index(x) for x in (-4, -2, 0, 2, 4)])
print('all checks passed')
