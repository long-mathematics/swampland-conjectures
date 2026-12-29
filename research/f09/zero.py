"""Algebra checks for zero.md, symmetric.md and threshold.md. Python 3 + SymPy."""

from itertools import combinations, product
from math import prod

import sympy as sp


def zero(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)


def disc(cube):
    x, y = sp.symbols('X Y')
    p = sp.Matrix(2, 2, lambda i, j: x*cube[0, i, j] + y*cube[1, i, j]).det()
    return p.coeff(x, 1).coeff(y, 1)**2 - 4*p.coeff(x, 2)*p.coeff(y, 2)


def charge(W, z):
    P = sp.Poly(W, *z)
    return sum((-1)**sum(e)*P.coeff_monomial(e)*P.coeff_monomial(tuple(1-i for i in e))
               for e in product((0, 1), repeat=4) if e[0] == 0)


def normalized():
    z = sp.symbols("z0:4")
    pairs = list(combinations(range(4), 2))
    c = dict(zip(pairs, sp.symbols("c01 c02 c03 c12 c13 c23")))
    words = list(product((0, 1), repeat=4))
    h = {e: sum(c[p]*prod(sp.I if i in p else -sp.I for i in range(4) if e[i])
                for p in pairs)/4 for e in words}
    W = sum(h[e]*prod(-z[i] for i in range(4) if e[i]) for e in words)
    u = [c[p]*c[tuple(i for i in range(4) if i not in p)] for p in pairs[:3]]
    K = sum(u)**2 - 2*sum(t*t for t in u)
    zero(charge(W, z) - sum(u))
    origin = dict.fromkeys(z, sp.I)
    for f in [W] + [sp.diff(W, t) for t in z]:
        zero(f.subs(origin))
    zero(sp.hessian(W, z).subs(origin).det() + K)
    r, s = sp.symbols("r s")
    for i in range(4):
        cube = {e: r*h[e[:i]+(0,)+e[i:]] + s*h[e[:i]+(1,)+e[i:]]
                for e in product((0, 1), repeat=3)}
        zero(4*disc(cube) - K*(r*r+s*s)**2)


def parity():
    u, v = sp.symbols("u v")
    entries = list(product((0, 1), repeat=3))
    f = dict(zip(entries, sp.symbols("f0:8")))
    h = dict(zip(entries, sp.symbols("h0:8")))
    N = sum((-1)**sum(e)*f[e]*h[tuple(1-i for i in e)] for e in entries)
    D = sp.expand(disc({e: u*f[e]+v*h[e] for e in entries}))
    coeff = D.coeff(u, 2).coeff(v, 2)
    assert sp.Poly(coeff - N**2, *f.values(), *h.values(), modulus=2).is_zero


def every_charge():
    m = sp.symbols("a b c")
    n = sum(m)
    y2 = (n**2 - 2*sum(t*t for t in m))/4
    d = [n/2 - t for t in m]
    p, q = m[1:]+m[:1], m[2:]+m[:2]
    w = sp.Symbol("w")
    S, *U = sp.symbols("S U1 U2 U3")
    W = n - sum(p[i]*U[i] for i in range(3)) - S*(1+prod(U))
    W += sum(q[i]*U[i-1]*U[i-2] for i in range(3))
    zero(charge(W.xreplace({u: -u for u in U}), (S, *U))-n)
    values = {S: n/2+w, **{U[i]: (d[i]-w)/p[i] for i in range(3)}}
    # Work in w = i y. Reduce numerators by w^2 + y^2 symbolically.
    for f in [W, *(sp.diff(W, t) for t in (S, *U)),
              sp.hessian(W, (S, *U)).det()+4*y2]:
        numerator, denominator = sp.cancel(f.xreplace(values)).as_numer_denom()
        assert w not in denominator.free_symbols
        zero(sp.rem(numerator, w**2+y2, w))
    a = sp.Symbol("a")
    for r in range(3):
        zero(12*y2.subs({m[j]: a+int(j < r) for j in range(3)})
             - (3*a+r)**2 + 4*int(r != 0))


def symmetric():
    a, b, c, d, A, B, C, u = sp.symbols("a b c d A B C u")
    pol = A*u*u+B*u+C
    p, r = [sp.Poly((j*u+k)*pol, u) for j, k in [(a, b), (c, d)]]
    n3 = 3*(p.nth(3)*r.nth(0)-p.nth(0)*r.nth(3))
    n3 += p.nth(1)*r.nth(2)-p.nth(2)*r.nth(1)
    zero(n3-(a*d-b*c)*(4*A*C-B**2))
    zero((2*A*d-c*B)**2 + c*c*(4*A*C-B**2) - 4*A*(A*d*d-B*c*d+C*c*c))
    # 240 is a period of all divisibility and residue tests e = 1,...,6.
    for x in range(1, 241):
        e = (1, 1, 2, 3, 1, 1, 6, 3)[x % 8]
        assert e == min(t for t in range(1, 7) if (3*x) % t == 0
                        and (3*x//t) % 4 in (0, 3))
        D = 3*x//e
        B = D % 2
        C = (D+B*B)//4
        a, b, c, d = (0, -3*e, 1, -B) if e <= 2 else (e, 0, 0, 3)
        assert a*d-b*c == 3*e and 4*C-B*B == D
        for j, k in ((a, b), (c, d)):
            assert (B*j+k) % 3 == (C*j+B*k) % 3 == 0


def threshold():
    z = s, u, v, r = sp.symbols("s u v r")
    c, n, d = sp.symbols("c n d")
    W = (s-u)*(v*r+c*c)+s*u+v*r-s*r-u*v
    zero(charge(W, z) - 2*c**2 - 2)
    values = dict.fromkeys(z, sp.I*c)
    for f in [W, *(sp.diff(W, t) for t in z), sp.hessian(W, z).det()+4*c*c]:
        zero(f.xreplace(values))
    t = n/6+d
    zero(t*t*(n-2*t) - n**3/54 - (n*n/6-2*d*d)*d)
    zero(t*(n-3*t) - n**2/12 + 3*d*d)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to check inequalities.")
    for check in (normalized, parity, every_charge, symmetric, threshold):
        check()
        print(check.__name__, "OK")
