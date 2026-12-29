"""Check the toric factorization in ten.md. Run with Python, NumPy and SymPy.

The sextic identity is compared coefficient by coefficient over the integers.
Only the flattening and ternary Hessian tests use modular interpolation.
"""
from itertools import combinations_with_replacement, permutations
from math import isqrt, prod
from pathlib import Path
import gzip

import numpy as np
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

if not __debug__:
    raise RuntimeError("run with assertions enabled")

ring0, P, Q, R, U, H, k, l, d, h, w = ring("P,Q,R,U,H,k,l,d,h,w", ZZ)
primes = [(134217757, 52809822), (134217781, 56944925),
          (134217799, 113097333), (134217823, 39526832),
          (134217877, 105860917), (134217931, 114529954),
          (134217943, 82395230)]


def exps(n):
    return [(a, b, c, n-2*j-a-b-c, j) for j in range(n//2+1)
            for a in range(n-2*j+1) for b in range(n-2*j-a+1)
            for c in range(n-2*j-a-b+1)]


quad = exps(2)
cubes = exps(3)
assert len(cubes) == 24 and len(quad) == 11
pairs = list(combinations_with_replacement(range(11), 2))
triples = list(combinations_with_replacement(range(11), 3))
axes = [8, 1, 10]  # PQ, RU, H
assert [quad[i] for i in axes] == [(1, 1, 0, 0, 0), (0, 0, 1, 1, 0), (0, 0, 0, 0, 1)]


def reduce_w(f):
    # w^2 = -1-w, w^3 = 1. Keep w as the last ring generator.
    data = {}
    for mon, coeff in f.items():
        t = mon[-1] % 3
        for e in ([0, 1] if t == 2 else [t]):
            m = mon[:-1] + (e,)
            data[m] = data.get(m, 0) + (-coeff if t == 2 else coeff)
    return f.ring.from_dict(data)


def table():
    # First return value: 9*scalar, 6*cubic, 243*Chow(quadratic monomials).
    val = [{}, {}, {}]
    full = np.zeros((2, 286, 10, 10, 4), dtype=np.int64)
    center = np.zeros((2, 286), dtype=np.int64)
    seen = set()
    norm = 0
    with gzip.open(Path(__file__).with_name("toric.txt.gz"), "rt") as f:
        for line in f:
            row, a, b, c, e, x, y = map(int, line.split())
            assert min(a, b, c, e) >= 0 and max(a, b, c) <= 9 and e <= 3
            assert 0 <= row < 311 and (row, a, b, c, e) not in seen
            seen.add((row, a, b, c, e))
            if row == 0:
                i, z = 0, (0,)*5
            elif row < 25:
                i, z = 1, cubes[row-1]
            else:
                i, t = 2, row-25
                z = tuple(map(sum, zip(*(quad[j] for j in triples[t]))))
                assert max(abs(x), abs(y)) < 2**30
                norm += abs(x) + abs(y)
                full[:, t, b, c, e] += (x, y)
                if not (a+b+c+e):
                    center[:, t] = (x, y)
            assert a-b+z[0]-z[1] == 0
            for j, coeff in enumerate([x, y]):
                m = z + (a, b, c, e, j)
                val[i][m] = val[i].get(m, 0) + coeff
    assert norm < 2**39
    assert np.max(abs(full)) < 2**30
    return [ring0.from_dict(x) for x in val], full, center


def check_sextic(val):
    scalar, J, C = val
    S = U**3 + U*H - 3*P*Q*R
    # 9*a*factor(M/a, a*N, L) for the first term.
    # For the second term a=l*z, and the outer multiplier contains another z.
    z = 1+d
    N, L = (1-w)*k*Q, (2+w)*R
    A3 = (2+w)*((P+k*(N+L))*(3*U**2+H)+3*w*U*(P*N+k*N*L+P*L)
                + w**2*(P**2*(1-w)*Q+k*N**2*L+L**2*P)
                - 3*P*N*L-3*k*(2*w+1)*U**3-3*w*k*U*H)
    r, N, L = l*z, -(1+2*w)*l*P, (1+2*w)*z*R
    B3 = -w*(2+w)*(z*(Q+r*(N+L))*(3*U**2+H)+3*w*z*U*(Q*N+r*N*L+Q*L)
                   + w**2*(-Q**2*(1+2*w)*P+z*r*N**2*L+z*L**2*Q)
                   - 3*z*Q*N*L-3*r*z*(2*w+1)*U**3-3*w*r*z*U*H)
    A3, B3 = reduce_w(A3), reduce_w(B3)
    a, b, n = 3*k, -3*w*l*z**2, 1+2*h
    D972 = reduce_w(27*((6*S+n*(a*B3+b*A3))**2 - 4*n*(2+n*a*b)*A3*B3)
                    + 72*(2+n*a*b)*H**3)
    assert not reduce_w(scalar*D972 - 243*J**2 + 72*C)
    for v, expected in [(scalar, 9), (J, 6*(S-2*(U-R)**3))]:
        for var in (h, k, l, d):
            v = v.subs(var, 0)
        assert v == expected
    print("Weighted sextic verified over the integers modulo w^2+w+1.", flush=True)


def check_center(center):
    # Work in eleven independent variables, in particular before any
    # quadratic substitutions.
    A, *vs = ring("n:11,w", ZZ)
    *x, W = vs
    pq, ru, H0 = [x[i] for i in axes]
    uu, rr = x[0], x[2]
    N = [3*(pq+ru-uu-t*(ru-rr)+t**2*(uu-2*ru+rr))-(1+t**2)*H0
         for t in (W**2, A.one, W)]
    lift = sum((int(a)+W*int(b))*prod(x[j] for j in t)
               for t, (a, b) in zip(triples, center.T))
    assert not reduce_w(lift-9*prod(N))
    H0 = [[lift.diff(x[i]).diff(x[j]).diff(x[8]) for j in axes] for i in axes]
    det = sum((-1)**(sum(i > j for i, j in combinations_with_replacement(perm, 2)))
              * prod(H0[i][j] for i, j in enumerate(perm))
              for perm in permutations(range(3)))
    assert reduce_w(det) and reduce_w(H0[0][0])
    print("Three central factors and pivot verified.", flush=True)


def evaluate(C, root, p):
    # k=1. Evaluate in h,d,l successively.
    v = (C[0]+root*C[1]) % p
    for length in (13, 37, 37):
        mat = np.array([[pow(t, j, p) for t in range(length)] for j in range(v.shape[-1])],
                       dtype=np.int64)
        v = np.moveaxis((v @ mat) % p, -1, 1)
    return v.reshape(286, -1)


def adj(m, p):
    a, b, c, d, e, f = m
    return [(d*f-e*e) % p, (c*e-b*f) % p, (b*e-c*d) % p,
            (a*f-c*c) % p, (b*c-a*e) % p, (a*d-b*b) % p]


def dot(a, b, p):
    return (a[0]*b[0]+a[1]*b[1]+a[2]*b[2]) % p


def check_split(C, root, p):
    vals = evaluate(C, root, p)
    lookup = {perm: (j, [0, 6, 2, 1][len(set(t))])
              for j, t in enumerate(triples) for perm in permutations(t)}

    def T(i, j, k):
        row, scale = lookup[i, j, k]
        return vals[row]*scale

    blocks = [[T(i, j, k) for j, k in combinations_with_replacement(axes, 2)]
              for i in axes]
    M = blocks[0]
    A, B, C0, D, E, F = adj(M, p)
    det = dot([A, B, C0], M, p)
    # All 4-by-4 minors bordering M, including when a sample pivot vanishes.
    weights = {}
    for i in range(11):
        if i not in axes:
            row = [T(i, 8, j) for j in axes]
            weights[i] = [dot(row, col, p) for col in ([A, B, C0], [B, D, E], [C0, E, F])]
    for j, k in pairs:
        if 8 in (j, k) and j in axes and k in axes:
            continue
        col = [T(i, j, k) for i in axes]
        for i, y in weights.items():
            assert np.array_equal(det*T(i, j, k) % p, dot(y, col, p))

    # Hessian determinant proportional to the restricted cubic.
    for s in range(4):
        for t in range(4-s):
            a, b, c, d, e, f = [(x+s*y+t*z) % p for x, y, z in zip(*blocks)]
            hd = dot([a, b, c], adj([a, b, c, d, e, f], p), p)
            val = (a+2*s*b+2*t*c+s*s*d+2*s*t*e+t*t*f) % p
            assert np.array_equal(det*val % p, hd*M[0] % p)


def main():
    val, C, center = table()
    check_center(center)
    check_sextic(val)
    assert len(set(p for p, _ in primes)) == 7
    for p, root in primes:
        assert 2**27 < p < 2**28 and all(p % i for i in range(2, isqrt(p)+1))
        assert 0 < root < p-1 and (root**2+root+1) % p == 0
        for v in (root, p-1-root):
            check_split(C, v, p)
        print("Checked both roots modulo", p, flush=True)
    print("All bordered minors and Hessian identities verified. Modulus > 2^189.")


if __name__ == "__main__":
    main()
