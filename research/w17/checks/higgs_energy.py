"""Exact algebra and independent capacity checks for the logarithmic law."""
from fractions import Fraction
from itertools import product
from sympy import (diff, expand, integrate, log, pi, simplify, sqrt,
                   symbols, Matrix, oo, eye)

a, b, c, d = symbols("a b c d", real=True)
mu = Matrix([2*(a*c+b*d), 2*(a*d-b*c), a*a+b*b-c*c-d*d])
assert expand(mu.dot(mu)-(a*a+b*b+c*c+d*d)**2) == 0
for n in (2, 3, 16):
    q = eye(n-1).row_join(-Matrix.ones(n-1, 1))
    assert q.rank() == n-1 and q*Matrix.ones(n, 1) == Matrix.zeros(n-1, 1)
    for i in range(n):
        for j in range(i):
            assert (q.T*(eye(n).col(i)-eye(n).col(j))[:-1, :]) == eye(n).col(i)-eye(n).col(j)

u, ep, s, L, R, v, r, t, M, x = symbols("u ep s L R v r t M x", positive=True)
w = sqrt(u*u+ep*ep)-ep
assert simplify(1-diff(w, u)**2-ep**2/(u*u+ep*ep)) == 0
# s=C0*(epsilon+e_r/epsilon) ensures both discarded flux bounds
# e_r/s^2 <= 1/(4*C0^2) and e_r/(epsilon*s) <= 1/C0.
e, C0 = symbols("e C0", positive=True)
threshold = C0*(ep+e/ep)
assert simplify(threshold**2-4*C0**2*e-C0**2*(ep-e/ep)**2) == 0
assert simplify(threshold*ep-C0*e) == C0*ep**2
# Dual Newtonian energy. The cross integral on two half-length intervals.
cross = log(L-r)-log(L/2-r)
assert simplify(integrate(cross, (r, 0, L/2))-L*log(2)) == 0
assert simplify(integrate(t**(-2), (t, 1/sqrt(M), oo)) - sqrt(M)) == 0
assert simplify(integrate(M, (t, 0, 1/sqrt(M))) - sqrt(M)) == 0
# Core and tail shell areas, including the two ends.
trial = (2*pi*L*r+4*pi*r**2)*(v/(r*log(L/R)))**2
assert simplify(integrate(trial, (r, R, L))-2*pi*v**2*L/log(L/R)
                -4*pi*v**2*(L-R)/log(L/R)**2) == 0
ell, D, z, A, B = symbols("ell D z A B", positive=True)
lam = 2*pi*v/D
assert simplify(2*lam*v*L-lam**2*L*D/(2*pi)-2*pi*v**2*L/D) == 0
assert simplify((L/ell)*(ell/L+z*ell*sqrt(M/L))-1-z*L*sqrt(M/L)) == 0
penalty = x*x/2 - A*log(B+z*x)
assert simplify(diff(penalty, x, 2)-1-A*z*z/(B+z*x)**2) == 0
# Direct discrete layer bound: diagonal part cut off at unit distance.
for n in (2, 3, 7, 32, 67):
    data = sum(Fraction(1, max(1, abs(i-j))) for i, j in product(range(n), repeat=2))
    harmonic = sum(Fraction(1, j) for j in range(1, n))
    assert data == n + 2*n*harmonic - 2*(n-1)
print("flat Higgs energy: moment maps, cutoff, capsule area and Newtonian coefficients passed")
