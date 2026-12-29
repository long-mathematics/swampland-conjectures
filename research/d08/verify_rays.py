"""D08 Theorem 9. Exact finite checks and high-precision comparison tests.

This script tests algebra and path models, not an infinite-time assertion.
Run under Python 3 with SymPy and mpmath, with assertions enabled.
"""
import itertools as it
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb

import sympy as sp
from mpmath import mp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

mp.dps = 100
E = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
H = (1,) * 4
L = E[0]
indices = tuple(it.permutations(range(4), 3))


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def mul(k, x):
    return tuple(k * z for z in x)


def tri(x, y, z):
    # A (2,2,2,2) hypersurface in (P^1)^4.
    return 2 * sum(x[i] * y[j] * z[k] for i, j, k in indices)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


@lru_cache(None)
def square(x):
    d = tri(x, x, H)
    if not d:
        return None
    return tuple(Fraction(tri(x, x, e), d) for e in E)


def flags():
    # Six rays in four dimensions. A prefix may be redundant.
    generators = E + (add(E[0], E[1]), add(E[1], E[2]))
    squares = set()
    for n in range(1, len(generators) + 1):
        for group in it.combinations(generators, n):
            a = add(*group)
            if tri(a, a, a) == 0 and square(a):
                squares.add(square(a))
    assert len(squares) == comb(4, 2)
    cases = Counter()
    deep = 0
    for order in it.permutations(generators):
        for k in range(1, len(order) + 1):
            n = add(*order[:k])
            if tri(n, n, n):
                break
        d1, d2 = order[:2]
        case = 'I' if square(d1) else 'III' if k == 2 else 'II'
        cases[case] += 1
        for alt in E:
            if alt != d1:
                assert tri(d1, alt, n) > 0
        if case == 'III':
            assert tri(d1, d2, d2) > 0
            continue
        deep += int(case == 'II' and k > 3)
        q = square(add(*order[:k-1]))
        short = d1 if case == 'I' else add(d1, d2)
        assert q == square(short) and q in squares
        assert dot(q, order[k-1]) > 0
        for other in squares - {q}:
            assert dot(other, short) > 0
        for i, j in it.combinations_with_replacement(order[:k-1], 2):
            assert all(tri(i, j, e) == tri(i, j, H) * qe
                       for e, qe in zip(E, q))
    assert deep and sum(cases.values()) == 720
    print("Redundant-generator orders:", dict(sorted(cases.items())),
          "case II with k > 3:", deep)
    # A positive covector on a long sum alone need not control x2.
    # This is a logical test only, not an admissible competing square.
    eps = Fraction(1, 10**40)
    assert dot(E[2], add(*E[:3])) == 1
    assert dot(E[2], (2, 1, eps, eps*eps)) == eps


def metric():
    # Derive the cometric via an independent tangent basis, without
    # normalizing t. Compare with the invariant Gram formula.
    for t in [(1, 1, 1, 1), (13, 5, 5, 1), (10**20, 10**9, 17, 1)]:
        F = tri(t, t, t)
        grad = sp.Matrix([tri(t, t, e) for e in E])
        B = sp.Matrix.hstack(*grad.T.nullspace())
        form = sp.Matrix(4, 4, lambda i, j: tri(t, E[i], E[j]))
        g = -3 * B.T * form * B / F
        A = sp.Matrix([L, H] + list(E[1:]))
        Y = sp.diag(*[2 / z for z in A * grad]) * A * form * B
        observed = Y * g.inv() * Y.T
        for i, j in it.product(range(A.rows), repeat=2):
            d, e = list(A.row(i)), list(A.row(j))
            expected = sp.Rational(4, 3) * (1 - F * tri(t, d, e) /
                                            (tri(t, t, d)*tri(t, t, e)))
            assert observed[i, j] == expected
    gstar = sp.Matrix([[4, 2], [2, 4]]) / 3
    for m in [sp.Matrix([[sp.sqrt(3)/2, 0], [-sp.Rational(1, 2), 1]]),
              sp.Matrix([[0, sp.sqrt(3)/2], [1, -sp.Rational(1, 2)]])]:
        assert sp.simplify(m * gstar * m.T) == sp.eye(2)
    # Variable-sign edge parametrization with c=E(P',P').
    h, c = sp.symbols("h c")
    speed2 = -(c + h**2/4 - h**2)
    assert sp.expand(speed2 - 3*h**2/4 + c) == 0
    print("Exact tangent-space Gram matrices and both orthonormal frames passed.")


def speed2(t, d):
    # Differentiate the normalized point itself.
    f = tri(t, t, t)
    v = add(d, mul(-tri(t, t, d)/f, t))
    return -3 * tri(t, v, v)/f


def shape(sign, w, radical=0):
    x = mp.exp(w)
    if sign == 1:
        return mul(1/mp.sqrt(8), (x, 1/x, 0, 0))
    y = 1/(4*(mp.sqrt(x*x + mp.mpf('0.25')) + x))
    return (radical, x, y, y)


def edge_tests():
    checks = 0
    for sign in (-1, 1):
        e = L if sign < 0 else H
        for far in (60, 600, 100000):
            s = 30
            for w0, w1 in [(1, 1), (1, mp.mpf(1)+mp.mpf('1e-18')),
                           (0, 7), (4, 0)]:
                p0, p1 = shape(sign, w0), shape(sign, w1, 1)
                z = tri(e, p0, p1)
                assert abs(tri(e, p1, p1)-1) < mp.mpf('1e-85')
                if w0 == w1:
                    assert abs(z-1) < mp.mpf('1e-85')
                    D = mp.mpf(0)  # possibly distinct lifts in the radical
                else:
                    D = mp.acosh(z)
                for lam in map(mp.mpf, ('0', '0.00001', '0.25', '0.75', '1')):
                    tau = s + lam * (far-s)
                    def weight(a):
                        return mp.sinh(a*D)/mp.sinh(D) if D else a
                    def derivative(a):
                        return D*mp.cosh(a*D)/mp.sinh(D) if D else 1
                    p = add(mul(weight(1-lam), p0), mul(weight(lam), p1))
                    dp = mul(1/mp.mpf(far-s), add(mul(-derivative(1-lam), p0),
                                                   mul(derivative(lam), p1)))
                    tol = mp.mpf('1e-73')
                    assert abs(tri(e, p, p)-1) < tol
                    assert abs(tri(e, p, dp)) < tol
                    assert abs(tri(e, dp, dp)+(D/(far-s))**2) < tol
                    dh = sign * 2/mp.sqrt(3)
                    a, b = mp.exp(tau*dh/2), mp.exp(-tau*dh)/3
                    t = add(mul(a, p), mul(b, e))
                    dt = add(mul(a, dp), mul(a*dh/2, p), mul(-dh*b, e))
                    err = abs(speed2(t, dt)-1-(D/(far-s))**2)
                    assert err < mp.exp(-tau/2) + tol, (sign, tau, err)
                    checks += 1
    print("Edge interpolation samples:", checks,
          "(both signs, radical lifts, small D and far endpoints).")


def interior_tests():
    # Leading plane spanned by the first two coordinate rays.
    # Change both the shape of U and the distribution of the tail V.
    count = 0
    for i, j in [(1, 1), (3, 2), (2, 3)]:
        for scale in (24, 48, 72):
            u, v = i*scale, j*scale
            a, b, d = mp.exp(u)/3, 3*mp.exp(v-u)/2, mp.exp(-v)/3
            D = mul(mp.mpf('0.25'), E[1])
            D2 = add(D, mul(2, L))
            alt = mul(2, E[2])   # (L D) alt = (L D) H = 1
            W = add(mul(a, L), mul(b, D), mul(d, H))
            W2 = add(mul(a, L), mul(b, D2), mul(d, alt))
            velocity = add(mul(i*a, L), mul((j-i)*b, D), mul(-j*d, H))
            tol = 1000 * mp.exp(-scale)
            assert abs(speed2(W, velocity) - (i*i-i*j+j*j)) < tol
            for x in map(mp.mpf, ('0', '0.3', '0.9', '1')):
                p = add(mul(1-x, W), mul(x, W2))
                q = add(W2, mul(-1, W))
                assert abs(tri(p, p, p)-1) < tol
                assert abs(speed2(p, q)) < tol
                count += 1
    print("Interior chord samples:", count, "(including the bisector).")


if __name__ == '__main__':
    flags()
    metric()
    edge_tests()
    interior_tests()
    print("All Theorem 9 consistency checks passed.")
