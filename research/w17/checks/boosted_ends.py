"""Tilted M5 data, opposite velocities and a derivative of the slow drift."""
from itertools import combinations
import sympy as s

h, c, v, w, G, p, u, W = s.symbols("h c v w G p u W", real=True)
g = s.diag(-1, 1, h**2)
for b in (-1, 1):
    f = s.Matrix([[0, -1, 0], [1, 0, b*c], [0, -b*c, 0]])
    op = s.simplify(g-f*g.inv()*f)
    assert op == s.Matrix([[0, 0, b*c], [0, c**2/h**2, 0], [b*c, 0, c**2+h**2]])
    n = s.Matrix([1, v*w, 0])
    assert s.simplify(n.dot(op.inv()*n)+1+(h/c)**2*(1-v*v*w*w)) == 0

    # Rest forms in t',U,z,s,i,j, with d ell = b dU.
    pull = s.eye(6)
    pull[0, 0], pull[0, 1], pull[1, 0], pull[1, 1] = G, -G*v, -G*v, G
    terms = {(4, 5, 3): p, (2, 1, 3): c, (0, 2, 1): b, (0, 4, 5): b}
    spatial = {}
    for idx in combinations(range(1, 6), 3):
        a = sum(coef*pull.extract(rr, idx).det() for rr, coef in terms.items())
        if a != 0:
            spatial[idx] = a
    assert spatial == {(3, 4, 5): p, (1, 2, 3): -G*c, (1, 4, 5): -b*G*v}
    # Right and left bends have identical oriented U integrals at each label.
    assert b*v*b + b*(-v)*b == 0

dsq = (1+p**2+(G*v)**2)*(1+(G/p)**2)
assert s.factor(dsq.subs(v**2, 1-1/G**2)-(p+G**2/p)**2) == 0
# The residual of a frozen first-order family has the form A(theta) theta'.
theta = s.Function("theta")
A = s.Function("A")
x = s.Symbol("x")
y = theta(u/W)
drift = A(y)*s.diff(y, u)
ref = s.diff(A(theta(x))*theta(x).diff(x), x)
assert s.simplify(W**2*s.diff(drift, u)-ref.subs(x, u/W)) == 0
print("Tilted time margin, laboratory flux, energy and drift orders passed.")
