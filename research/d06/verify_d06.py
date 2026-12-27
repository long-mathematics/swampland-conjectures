#!/usr/bin/env python3
"""Checks for papers/dense-directions.pdf (catalog entry D06).

Exact: intersection forms from toric and product ambient spaces, the flops, the shrinking divisors,
positivity of the volume on the fundamental cones, and the metric formula on two-parameter slices.
Numerical: lengths of the slices.  Needs sympy and mpmath.
"""
from itertools import product
import sympy as sp
import mpmath as mp

x, y, s = sp.symbols('x y s')


def polar(F, a, b, c):
    """Symmetric trilinear form with polar(F,t,t,t) = F(t)."""
    f = lambda u: F.subs({x: u[0], y: u[1]}, simultaneous=True)
    add = lambda *v: tuple(sum(c) for c in zip(*v))
    return sp.Rational(1, 6) * (f(add(a, b, c)) - f(add(a, b)) - f(add(a, c)) - f(add(b, c)) + f(a) + f(b) + f(c))


# ---- metric on a slice: G = -(1/2) dd log F restricted to F = const, coordinate s on the ray (1,s) ----
a0, a1, a2, a3 = sp.symbols('a0:4')
F = a0*x**3 + a1*x**2*y + a2*x*y**2 + a3*y**3
f = F.subs({x: 1, y: s})
G = -sp.Rational(1, 2) * sp.hessian(sp.log(F), (x, y))
t = sp.Matrix([1, s]); e = sp.Matrix([0, 1]); G1 = G.subs({x: 1, y: s})
proj = (e.T*G1*e)[0] - (e.T*G1*t)[0]**2/(t.T*G1*t)[0]
g = (2*sp.diff(f, s)**2 - 3*f*sp.diff(f, s, 2)) / (6*f**2)
assert sp.simplify(proj - g) == 0
assert sp.degree(sp.expand(2*sp.diff(f, s)**2 - 3*f*sp.diff(f, s, 2)), s) == 2
for k in (1, 2):
    assert sp.Rational(2*k*k - 3*k*(k-1), 6) == sp.Rational(1, 3)     # both kinds of zero of F: g ~ 1/(3 (s-s0)^2)
print('slice metric formula; ends with F = 0 lie at infinite distance')


def density(F):
    f = sp.expand(F.subs({x: 1, y: s})); d = sp.diff(f, s)
    return sp.lambdify(s, sp.sqrt(sp.expand(2*d**2 - 3*f*sp.diff(d, s))/6)/f, 'mpmath')


def length(F, lo, hi):
    return mp.re(mp.quad(density(F), [lo, (lo + hi)/2 if hi != mp.inf else lo + 1, hi]))


# ---- Example 1: complete intersection (1,1),(1,1),(2,2) in P3 x P3 ----
A = sp.expand((x + y)**2 * (2*x + 2*y))
def number(m, n): return sp.Poly(A * x**m * y**n, x, y).coeff_monomial(x**3*y**3)
F1 = sum(sp.binomial(3, k)*number(3-k, k)*x**(3-k)*y**k for k in range(4))
assert sp.expand(F1 - (2*x**3 + 18*x**2*y + 18*x*y**2 + 2*y**3)) == 0
flop = F1.subs({x: x + 6*y, y: -y}, simultaneous=True)               # covering involution of X -> P3
assert sp.expand(F1 - flop - 112*y**3) == 0                          # differs by flopped curves only
i1, i2 = sp.Matrix([[1, 6], [0, -1]]), sp.Matrix([[-1, 0], [6, 1]])
assert i1**2 == i2**2 == sp.eye(2) and abs((i1*i2).trace()) > 2      # translation of infinite order
L1 = length(F1, 0, mp.inf)
print('P3xP3: form 2,6,6,2; F - F(iota) = 112 y^3; fundamental interval of length', mp.nstr(L1, 8))

# ---- Example 2: hypersurface of degree 6 in P(1,1,1,1,2) through z4 = z5 = 0, small resolution ----
# toric ambient space with charges D1=D2=D3=(0,1), D4=(-1,2), D5=(1,-1), D6=(1,0) in the basis (D6,D1)
rays = {1: (-1, -1, -1, -1), 2: (0, 0, 0, 1), 3: (0, 0, 1, 0), 4: (0, 1, 0, 0), 5: (-1, 1, 0, 0), 6: (1, 0, 0, 0)}
charges = {1: (0, 1), 2: (0, 1), 3: (0, 1), 4: (-1, 2), 5: (1, -1), 6: (1, 0)}
for k in range(2):
    assert all(sum(charges[i][k]*rays[i][j] for i in rays) == 0 for j in range(4))
K = tuple(sum(charges[i][k] for i in rays) for k in range(2)); assert K == (1, 4)
# unknown quartic numbers N_k = x^(4-k) y^k with x = D6, y = D1; relations D5 D6 = 0 and D1 D2 D3 D4 = 0
N = sp.symbols('N0:5'); num = lambda P: sum(c*N[m[1]] for m, c in sp.Poly(sp.expand(P), x, y).terms())
eqs = [num((x - y)*x*q) for q in (x**2, x*y, y**2)] + [num(y**3*(2*y - x))]
det = abs(sp.Matrix([rays[1], rays[2], rays[3], rays[6]]).det()); assert det == 1
sol = sp.solve(eqs + [num(y**3*x) - 1], N, dict=True)[0]
F2 = sum(sp.binomial(3, k)*num(x**(3-k)*y**k*(K[0]*x + K[1]*y)).subs(sol)*x**(3-k)*y**k for k in range(4))
assert sp.expand(F2 - (5*x**3 + 15*x**2*y + 15*x*y**2 + 3*y**3)) == 0
E5 = (1, -1)
assert polar(F2, (1, 0), (1, 0), E5) == 0 and all(polar(F2, (1, 0), E5, v) == 0 for v in ((1, 0), (0, 1)))
assert polar(F2, E5, E5, E5) == 2                                     # degree two del Pezzo surface
F2p = sp.expand(F2 - 20*x**3)                                         # flop of the 20 curves P4 = P5 = 0
E4, D = (-1, 2), (-1, 5)
assert all(polar(F2p, D, E4, v) == 0 for v in ((1, 0), (0, 1))) and polar(F2p, E4, E4, E4) == 9   # P2
assert F2.subs({x: 1, y: 0}) == 5 and F2p.subs({x: -1, y: 5}) == 90
swap = lambda P: P.subs({x: y, y: x}, simultaneous=True)              # use the ray (s,1), s = x/y
L2 = length(swap(F2), 0, mp.inf) + length(swap(F2p), mp.mpf(-1)/5, 0)
print('P(1,1,1,1,2)[6]: ends with D^3 = 5 (degree two del Pezzo) and 90 (P2); total length', mp.nstr(L2, 8))

# ---- volume positive on the closed fundamental cones: all coefficients positive in the generators ----
F2q = sp.expand(F2p.subs({x: -y, y: x + 5*y}, simultaneous=True))     # phase X' with generators (0,1),(-1,5)
for P in (F1, F2, F2q):
    assert all(c > 0 for c in sp.Poly(P, x, y).coeffs()) and len(sp.Poly(P, x, y).terms()) == 4
print('t^3 > 0 on both closed fundamental cones: finite diameter')

# ---- Example 3: P(1,1,1,6,9)[18], generators H, L; one end finite (P2), one end infinite ----
F3 = 9*x**3 + 9*x**2*y + 3*x*y**2                                     # t = x H + y L
assert all(polar(F3, (1, 0), (1, -3), v) == 0 for v in ((1, 0), (0, 1))) and polar(F3, (1, -3), (1, -3), (1, -3)) == 9
assert F3.subs({x: 0, y: 1}) == 0
L3 = length(F3, 0, 1)
rate = density(F3)(mp.mpf(10)**8)*mp.mpf(10)**8
assert abs(rate - 1/mp.sqrt(3)) < 1e-6
print('P(1,1,1,6,9)[18]: distance from H+L to the P2 end', mp.nstr(L3, 8), '; other end logarithmic with 1/sqrt(3)')

# ---- a straight unit-speed motion in the interval folds; the distance never exceeds the length ----
fold = lambda u, L: abs((u + L) % (2*L) - L)
assert all(0 <= fold(mp.mpf(k)/7, L1) <= L1 for k in range(-2000, 2000))
print('all checks passed')
