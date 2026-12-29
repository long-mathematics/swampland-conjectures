"""Identities and exponents behind the conformal lower comparison."""
from sympy import (Rational, diff, pi, simplify,
                   sqrt, symbols, tanh, cosh, sinh, trigsimp)

k, v, u, ep, t, r, l, m, h, p = symbols("k v u ep t r l m h p", positive=True)
# Conformal weights and integrated flux.
assert [5 - 4*j for j in (1, 2, 0)] == [1, -3, 5]
assert [4 - 4*j for j in (1, 2, 0)] == [0, -4, 4]
psi = 1 + k**2*m/(4*pi*r)
assert simplify(-4*pi*r*r*diff(psi, r)-k**2*m) == 0
# The scalar test and the square from multiplying the log constraint.
A = cosh(k*v)/cosh(k*u)
z = cosh(k*v)*tanh(k*u)/k
assert trigsimp(A**2-(diff(A, u)/k)**2-diff(z, u)**2) == 0
assert trigsimp(z.subs(u, v)-sinh(k*v)/k) == 0
assert trigsimp(A.subs(u, v)-1) == 0
assert simplify((A*t-diff(A, u)*h)**2-(diff(A, u)*h)**2
                -A**2*t**2+diff(A**2, u)*h*t) == 0
y = symbols("y", positive=True)
assert simplify(1-diff(sqrt(y*y+ep*ep)-ep, y)**2-ep**2/(y*y+ep*ep)) == 0
# On a weighted bad set, Cauchy-Schwarz cancels the volume weights.
assert simplify(sqrt(psi**(-4)*p**2)*sqrt(psi**4*h**2)-p*h) == 0
# Kernel factorization including the endpoint p=2.
q = 2*p/(p+2)
assert simplify(q/p+q/2-1) == 0 and simplify(2/p+2*(Rational(1,2)-1/p)-1) == 0
assert simplify(1/(2-q)-(p+2)/4) == 0
# Log area penalty. Here b=log(S), e=log(Ck).
b,e,g = symbols("b e g", real=True)
a_upper_cost = (e + b/l + g)/(1-1/l)
assert simplify(a_upper_cost-e-(e+b+l*g)/(l-1)) == 0
# Dirichlet coupling of shell mass and energy.
D = symbols("D", positive=True)
V = sinh(k*v)/k
lam = 2*pi*V/D
assert simplify(2*lam*V-lam**2*D/(2*pi)-2*pi*V**2/D) == 0
# First correction to the coefficient of the flat result.
assert (V**2).series(k, 0, 4).removeO().expand() == v**2 + k*k*v**4/3
print("Conformal lower bound: weights, calibrated deficit and shell comparison passed.")
