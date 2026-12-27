#!/usr/bin/env python3
"""Exact checks for papers/species-slope.pdf (catalog entry E04).  Needs sympy."""
from fractions import Fraction as Q
import random
import sympy as sp

random.seed(4)
quarter = Q(1, 4)

# ---- 6D: |grad log Lambda|^2 = (1/4)(1 - a^2/(a.j)^2) for Lambda = (-a.j)^(-1/2), metric -v^2 on j^2 = 1 ----
# Independent check: Gram-Schmidt basis of the tangent space, no use of the closed formula.
def dot(u, v): return u[0]*v[0] - sum(p*q for p, q in zip(u[1:], v[1:]))

def slope2(a, j):
    """Computed for any j with j^2 > 0 after rescaling to j^2 = 1; exact rationals."""
    jj = dot(j, j); n = len(j); basis = []; total = Q(0)
    for k in range(1, n):
        v = [Q(0)]*n; v[k] = Q(1)
        c = dot(v, j)/jj; v = [p - c*q for p, q in zip(v, j)]
        for w, ww in basis:
            c = dot(v, w)/ww; v = [p - c*q for p, q in zip(v, w)]
        ww = dot(v, v); assert ww < 0
        basis.append((v, ww)); total += dot(a, v)**2/(-ww)
    return total*jj/(4*dot(a, j)**2)

for T in (1, 2, 5, 8, 9, 10, 11, 17, 25, 40):
    a = [Q(-3)] + [Q(1)]*T                       # K of P^2 blown up at T points
    assert dot(a, a) == 9 - T
    n = 0
    while n < 12:
        j = [Q(random.randint(T + 3, 6*T + 12))] + [Q(-random.randint(-3, 9), random.randint(1, 4)) for _ in range(T)]
        if dot(j, j) <= 0 or dot(a, j) == 0: continue
        n += 1
        val = slope2(a, j)
        assert val == quarter*(1 - (9 - T)*dot(j, j)/dot(a, j)**2)
        assert (val < quarter) if T < 9 else (val == quarter if T == 9 else val > quarter)
print('6D slope formula; below, equal to, above 1/4 for T < 9, T = 9, T > 9')

# comparison with 2310.07213, eq. (5.41): Hirzebruch surfaces
D = sp.symbols('Delta', real=True); L = (3*sp.cosh(D) - sp.sinh(D))**sp.Rational(-1, 2)
assert sp.simplify((sp.diff(sp.log(L), D)**2 - sp.Rational(1, 4)*(1 - 8*L**4)).rewrite(sp.exp)) == 0

# ---- 24 five-branes between two E8 walls: F_12 blown up at 24 points on the +12 curve, T = 25 ----
# J = h H + b F - sum x_i E_i;  H^2 = 12, H.F = 1, F^2 = 0, E_i^2 = -1
def data(h, b, xs):
    J2 = 12*h*h + 2*h*b - sum(x*x for x in xs)
    S0, S1 = b, 12*h + b - sum(xs)               # the two (-12)-curves
    return J2, S0, S1, S0 + S1 + 2*h             # last entry: -K.J
def s2(h, b, xs):
    J2, S0, S1, P = data(h, b, xs)
    assert J2 > 0 and min(S0, S1) > 0 and all(0 < x < h for x in xs)
    return quarter*(1 + 16*J2/P**2)
assert 12 - 24 == -12 and 8 - 24 == 9 - 25       # H - sum E_i has square -12; K^2 = 9 - T
assert s2(Q(1), Q(1), [Q(1, 2)]*24) == Q(9, 4)
near = s2(Q(1), Q(1, 10**6), [Q(1, 2)]*24)
assert Q(25, 4) - Q(1, 10**4) < near < Q(25, 4)
for _ in range(20000):
    h = Q(1); b = Q(random.randint(1, 60), random.randint(1, 40))
    xs = [Q(random.randint(1, 39), 40) for _ in range(24)]
    J2, S0, S1, P = data(h, b, xs)
    if J2 <= 0 or S1 <= 0: continue
    assert P*P > Q(2, 3)*J2 and quarter < s2(h, b, xs) < Q(25, 4)
print('T = 25: slope^2 between 1/4 and 25/4; 9/4 at the symmetric point; bound for d = 6 is 1/4')

# ---- 5D: X(2,86), phase II of 2310.07213, Section 5.2.2 ----
X, Y, x, y, e = sp.symbols('X Y x y epsilon', positive=True)
F = 5*X**3 + 12*X**2*Y - 16*Y**3                  # t^3
c2 = 50*X + 56*Y
at = lambda f, v: f.subs({X: v[0], Y: v[1]}, simultaneous=True)
wall, E = (4, -1), (1, -1)
hess = sp.hessian(F, (X, Y))
assert at(F, wall) == 144 and at(hess, wall)*sp.Matrix(E) == sp.zeros(2, 1)       # D.E = 0 in H^4
assert at(F, E) == 9 and at(c2, E) == -6 and at(c2, wall) == 144                   # E = P^2
t = (4 - e, -1 + e)
def slope5(F, c2, t):
    Ft = at(F, t); g1 = sp.Matrix([sp.diff(F, X), sp.diff(F, Y)]).subs({X: t[0], Y: t[1]}, simultaneous=True)
    v = sp.Matrix([g1[1], -g1[0]])                                                # t^2.v = 0
    tvv = (v.T*hess.subs({X: t[0], Y: t[1]}, simultaneous=True)*v)[0]/6
    return sp.cancel(at(c2, tuple(v))**2/(4*at(c2, t)**2*(-3*tvv/Ft)))
val = slope5(F, c2, t)
assert sp.limit(val*e, e, 0) == sp.Rational(1, 432)
assert sp.limit(val*e, e, 0) == sp.Rational((-6)**2*144, 4*144**2*3*9)
root = [r for r in sp.Poly(sp.numer(sp.together(val - sp.Rational(1, 3))), e).nroots() if abs(sp.im(r)) < 1e-12 and 0 < sp.re(r) < 1]
print('5D X(2,86): slope^2 ~ 1/(432 epsilon) at the P^2 wall; equals 1/3 at epsilon =', [sp.N(r, 6) for r in root])
# phase I agrees with the source: slope^2 below 1/3
FI = 5*X**3 + 12*X**2*Y
def phaseI(u):
    global hess
    old, hess = hess, sp.hessian(FI, (X, Y)); r = slope5(FI, 50*X + 24*Y, (sp.Integer(1), u)); hess = old; return r
assert all(phaseI(sp.Rational(k, 7)) < sp.Rational(1, 3) for k in range(1, 200))
for k in range(1, 10):                                                            # del Pezzo surface of degree k
    chi = 12 - k; assert chi - k == 12 - 2*k and (12 - 2*k == 0) == (k == 6)
print('all checks passed')
