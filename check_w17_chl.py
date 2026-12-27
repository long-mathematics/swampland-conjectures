#!/usr/bin/env python3
"""Exact finite checks for w17-chl.tex. Python 3.10+, SymPy.
Construct K directly from the semistable elliptic K3 fibration. Enumerate
short dual vectors by rational LDL decomposition. No floating cutoffs.
"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from itertools import product
from sympy import Matrix, eye, zeros, diag
from sympy.matrices.normalforms import hermite_normal_form


def short_vectors(G, bound):
    """All integer x with x'Gx <= bound. The intervals include both ends."""
    n = G.rows
    L, D = G.LDLdecomposition(hermitian=False)
    U = [[F(L[j, i]) for j in range(n)] for i in range(n)]
    d = [F(D[i, i]) for i in range(n)]
    assert all(t > 0 for t in d)
    x = [0] * n

    def descend(i, left):
        if i < 0:
            yield tuple(x), bound - left
            return
        c = sum((U[i][j]*x[j] for j in range(i+1, n) if x[j]), F(0))
        a, b = c.numerator, c.denominator
        t = left * b*b / d[i]
        radius = isqrt(t.numerator // t.denominator)
        for z in range(-((radius + a)//b), (radius - a)//b + 1):
            x[i] = z
            yield from descend(i-1, left - d[i]*(z+c)**2)
        x[i] = 0
    yield from descend(n-1, F(bound))


def check(p, steps):
    b = len(steps)
    assert b*(p+1) == 24
    # Each block has cyclic intersection matrix of type affine A_(p-1).
    # Coordinates are numbered in physical cyclic order, not section order.
    T = zeros(p)
    for i in range(p):
        T[(i+1) % p, i] = 1
    H = diag(*([2*eye(p)-T-T.T]*b))
    g = diag(*(T**s for s in steps))
    N = b*p
    # B contains C_00, and all C_ai with physical index i>0.
    cols = [i for i in range(N) if i % p]
    V = Matrix.hstack(*(eye(N)[:, i] - eye(N)[:, 0] for i in cols))
    G0 = V.T*H*V
    assert G0.det() == p**(b+2)
    # Pair the section difference with every fiber component (sign reversed).
    pair = zeros(N, 1)
    for a, s in enumerate(steps):
        pair[a*p] = 1
        pair[a*p+s] = -1
    c = G0.inv()*V.T*pair
    assert H*V*c == pair and all(t.is_Integer for t in p*c)
    M = hermite_normal_form(Matrix((p*eye(len(cols))).row_join(p*c).tolist()))/p
    assert M.det() == F(1, p)
    W = V*M
    G = W.T*H*W
    assert G.det() == p**b and all(t.is_Integer for t in G)
    assert all(t%2 == 0 for t in G.diagonal())
    proj = G.inv()*W.T*H
    action = proj*g*W
    assert action.T*G*action == G and action**p == eye(G.rows)
    jump = action-eye(G.rows)
    assert abs(jump.det()) == p**b
    assert all(t.is_Integer for t in p*jump.inv())
    # Use only different fibers and different section labels.
    edges = []
    for a, c, i, j in product(range(b), range(b), range(p), range(p)):
        if a < c and i != j:
            edges.append(proj[:, a*p+(i*steps[a])%p] -
                         proj[:, c*p+(j*steps[c])%p])
    Z = jump.row_join(Matrix.hstack(*edges))
    assert all(t.is_Integer for t in Z)
    assert abs(hermite_normal_form(Matrix(Z.tolist())).det()) == p
    # Integer Gram matrix for the dual lattice with square scaled by p.
    Hdual = p*G.inv()
    assert all(t.is_Integer for t in Hdual)
    A = [list(map(int, Hdual.row(j))) for j in range(G.rows)]
    hits = Counter()
    for y, norm in short_vectors(Hdual, 2*p):
        if not norm:
            continue
        key = tuple(sum(v*w for v, w in zip(row, y)) % p for row in A)
        assert norm in (2*p-2, 2*p) and any(key)
        hits[int(norm), key] += 1
    # In L=H^2(-1), D(K) is opposite to D(I), with a square for p=7.
    def q(v):
        return (v[0]*v[1]+(v[2]*v[3] if p==5 else v[2]**2)) % p
    dist = Counter(q(v) for v in product(range(p), repeat=b))
    tally = Counter((norm, mult) for (norm, _), mult in hits.items())
    assert tally[2*p, b*p] == dist[0]-1
    assert tally[2*p-2, p] == dist[p-1]
    assert sum(tally.values()) == dist[0]-1+dist[p-1]
    assert [r for r in range(p) if r*(p-r) <= p] == [0, 1, p-1]
    assert [a for a in range(p) if a in (0, 1) and 4*a % p in (0, 1)] == [0]
    for s in range(1, (p+1)//2):
        assert (s*s+p-1+p-1)//p == s
    print(f"p={p}: rank K={G.rows}, det K={G.det()}, "
          f"cross-fiber rank={b-1}, short dual data={dict(tally)}")


if __name__ == "__main__":
    check(5, [1, 1, 2, 2])
    check(7, [1, 2, 3])

