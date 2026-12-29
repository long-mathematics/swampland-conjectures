"""Exact checks for coupling.md and small.md. Run with Python 3 and SymPy."""

from fractions import Fraction as Q
from itertools import product
from math import prod

import sympy as sp


def zero(expression):
    if sp.cancel(expression) != 0:
        raise AssertionError(sp.factor(expression))


def source_conventions():
    """Pair the coefficients of W using (1,-S), (1,U_i)."""
    z = sp.symbols("S U1 U2 U3")
    mf, mh, nf, nh = (sp.symbols(f"{name}0:4") for name in ("mf", "mh", "nf", "nh"))
    m, n = ([a + z[0] * b for a, b in zip(F, H)] for F, H in [(mf, mh), (nf, nh)])
    W = sp.Poly(n[0] - m[0] * prod(z[1:]) + sum(
        n[i] * z[i] + m[i] * prod(z[j] for j in (1, 2, 3) if j != i)
        for i in (1, 2, 3)), *z)
    v = {e: (-1)**e[0] * W.coeff_monomial(e) for e in product((0, 1), repeat=4)}
    charge = sum((-1)**sum(e) * val * v[tuple(1 - j for j in e)]
                 for e, val in v.items() if e[0] == 0)
    zero(charge - sum(mh[i] * nf[i] - mf[i] * nh[i] for i in range(4)))


def check_root(W, data, determinant):
    """Differentiate the four one-conjugate equations and their conjugates."""
    z = sp.symbols("S U V R Sc Uc Vc Rc")
    eqs = []
    for start in (0, 4):
        for i in range(4):
            args = list(z[start:start+4])
            args[i] = z[4-start+i]
            eqs.append(W(*args))
    S, U, Sc, Uc = data
    substitution = dict(zip(z, [S, U, U, U, Sc, Uc, Uc, Uc]))
    for equation in eqs:
        zero(equation.xreplace(substitution))
    matrix = sp.Matrix(eqs).jacobian(z).xreplace(substitution).applyfunc(sp.factor)
    zero(matrix.det(method="domain-ge") - determinant)


def examples():
    t, w = sp.symbols("t w")
    # w = i sqrt((N-3t)/t), hence w != 0, t > 0.
    N = t * (3 - w**2)
    k = t**3 * (1 - w**2)
    check_root(lambda s, u, v, r: -k + N*s - s*(u+v+r) + u*v*r,
               [t**2*(1+w), t*(1-w), t**2*(1-w), t*(1+w)],
               4096*t**14*w**10)
    # For the example at 4p, translate by p in the three spatial
    # variables and by p^2 in S, using the inverse substitution in W.
    p, s, u, v, r = sp.symbols("p s u v r")
    zero(-2*p**3 + 4*p*(s+p**2) - (s+p**2)*(u+v+r+3*p)
         + (u+p)*(v+p)*(r+p) - (p*s - s*(u+v+r) + p*(u*v+v*r+r*u) + u*v*r))
    # Now w = U with |w|=1, Re(w)>0, Im(w)<0. Neither w^2+1
    # nor w^2-4w+1 can vanish there. The latter has two real roots.
    t = 2*w/(1+w**2)
    N = 2*(t + 1/t - 1)
    S = N/2 + (t-1)*(1-t*w)/t
    zero(16*(S-N/2)**4 - (N-2)**3*(N+6))
    check_root(lambda s, u, v, r: N-u-v-r+u*v+v*r+r*u-s*(1+u*v*r),
               [S, w, N-S, 1/w],
               (w-1)**18*(w+1)**10*(w**2-4*w+1)/(w**12*(w**2+1)**3))


def products():
    a = sp.symbols("a1:4")
    b = sp.symbols("b1:4")
    y = sp.Symbol("y")
    c = [(1+w*w)/v for v, w in zip(a, b)]
    A, B, C = map(prod, (a, b, c))
    N = y*(A+C+2*B)
    E = y*(A-C)/2
    p, q = ([y*(f[i]*b[i-1]*b[i-2] + b[i]*g[i-1]*g[i-2]) for i in range(3)]
            for f, g in [(a, c), (c, a)])
    shift = y*y * (sum(b[i]**2*b[i-1]**2 for i in range(3)) + N*B/y)
    for i in range(3):
        zero(p[i]*q[i] - y*y*b[i]**2 - shift)
    zero(N*N/4 - y*y - sum(y*y*w*w for w in b) - shift - E*E)
    zero(prod(p) - prod(q) + 2*E*shift)
    k, u, v, m, w = sp.symbols("k u v m w")
    # In the negative-shift case w = sqrt((k+u)(k+v)/k).
    zero((m*m/4-u-v-2*k)*k + k*(k+u) + k*(k+v) + k*w*w - m*k*w
         - k*(w-m/2)**2)


def bounds():
    for n in range(2, 8):
        limit_squared = Q((n-2)**3*(n+6), 16) if n > 2 else Q(9, 16)
        upper_T = Q(2) if n <= 5 else Q(109, 50)
        assert max(Q(0), Q(n*n, 4)-upper_T)**2 < limit_squared
        assert limit_squared > Q(n**4, 256)**2
        assert limit_squared > Q(n, 4)**8
        assert limit_squared >= Q(n*n, 12)**2
        assert (limit_squared == Q(n*n, 12)**2) == (n == 3)
        if n >= 6:
            assert limit_squared > 36
    assert 4*Q(59, 150)**3 < 1
    assert Q(109, 100)**2 / Q(9, 100) > Q(49, 4)
    X, u = Q(9, 4), Q(1, 40)
    d = 4/(15*X**2)
    delta = 9*d/5
    assert d/X < u and 2*X**2*d*(1-u-u*u) > Q(1, 2)
    assert 6+8*u+3*u*u < Q(25, 4)
    assert 1-Q(25, 4)*u*u > Q(99, 100)**2
    assert Q(25, 4)/Q(199, 100) < Q(9, 5)**2
    assert X**2-delta**2 > max(2*X, X**2/2)
    assert 4*delta*(X+3*delta) < 1
    u = Q(1, 32)
    assert (6-8*u)/(4*(1+u)**2) > Q(27, 20)
    assert (6+8*u+3*u*u)/(4*(1-u-u*u)**2) < Q(17, 10)
    assert Q(17, 10)*15**2 < Q(27, 20)*17**2
    for n in range(32):
        assert abs(n**3 - 32*((n**3+16)//32)) <= 15
        assert (n**3 % 32 == 0) == (n % 4 == 0)


def rounding():
    for n, value in enumerate(["0.8660", "1.495", "2.076", "2.632", "3.175",
                               "4.000", "5.061", "6.249"], start=3):
        radius = Q(1, 2*10**len(value.split(".")[1]))
        lo, hi = Q(value)-radius, Q(value)+radius
        if n < 8:
            assert lo**4 < Q((n-2)**3*(n+6), 16) < hi**4
        else:
            k = (n**3+16)//32
            a, b = Q(0), Q(n, 3)
            for _ in range(48):
                t = (a+b)/2
                if t*t*(n-2*t) < k:
                    a = t
                else:
                    b = t
            assert lo**2 < (n-3*b)*a**3 <= (n-3*a)*b**3 < hi**2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to check inequalities.")
    for check in (source_conventions, examples, products, bounds, rounding):
        check()
        print(check.__name__, "OK")
