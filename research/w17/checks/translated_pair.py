"""Integral translation characters and an independent circle bundle example."""
from collections import Counter
from itertools import product
from math import gcd
import sympy as s

G = tuple(product(range(8), repeat=2))
orders = (1, 2, 4, 8)


def scale(n, g):
    return tuple(n*u % 8 for u in g)


def dot(v, w):
    return sum(a*b for a, b in zip(v, w)) % 8


def subgroup(v, w):
    return frozenset(((i*v[0]+j*w[0]) % 8, (i*v[1]+j*w[1]) % 8) for i, j in G)


def exponent_mod(k):
    return min(n for n in orders if all(scale(n, x) in k for x in G))


ks = {subgroup(v, w) for v, w in product(G, repeat=2)}
table = Counter()
for k in ks:
    b = min(n for n in orders if all(scale(n, x) == (0, 0) for x in k))
    c = len(k)//b
    d = max(1, len(k)//8)
    assert b % c == 0 and c % d == 0
    e = exponent_mod(k)
    ann = [v for v in G if all(dot(v, u) == 0 for u in k)]
    assert len(ann)*len(k) == 64
    # Explicitly detect the residual section difference by linking characters.
    readings = {dot(x, a) for x in G for a in ann}
    unseen = {x for x in G if all(dot(x, a) == 0 for a in ann)}
    assert unseen == k and e == 8//c
    assert readings == set(range(0, 8, c))
    for n in range(-16, 17):
        assert all((n*r) % 8 == 0 for r in readings) == (n % e == 0)
    if len(k) <= 8:
        assert 2 in {(2*r) % 8 for r in readings} or 4 in {(2*r) % 8 for r in readings}
    if len(k) <= 2:
        assert 2 in {(2*r) % 8 for r in readings}
    table[c, b, d, len(ann)*(c//d), e] += 1
assert table == {
    (1, 1, 1, 64, 8): 1, (1, 2, 1, 32, 8): 3, (1, 4, 1, 16, 8): 6,
    (2, 2, 1, 32, 4): 1, (1, 8, 1, 8, 8): 12, (2, 4, 1, 16, 4): 3,
    (2, 8, 2, 4, 4): 6, (4, 4, 2, 8, 2): 1, (4, 8, 4, 2, 2): 3,
    (8, 8, 8, 1, 1): 1}
print("All 37 quotient groups, residual exponents and annihilators agree.")

# Composition in the elementary bundle, written on the universal cover.
x, y, z = s.symbols("x y z")
q = s.Matrix([x, y, z])
X = s.Matrix([x+1, y, z+8*y])
Y = s.Matrix([x, y+1, z])
Z = s.Matrix([x, y, z+1])
g = s.Matrix([x+s.Rational(1, 8), y, z+y])


def compose(f, a):
    return f.xreplace(dict(zip(q, a)))


def power(f, n):
    v = q
    for _ in range(n):
        v = compose(f, v)
    return v


def theta(f):
    return s.Matrix([[0, -8*f[0], 1]])*f.jacobian(q)


assert power(g, 8) == X
assert compose(X, Y) == compose(power(Z, 8), compose(Y, X))
assert compose(g, Y) == compose(Z, compose(Y, g))
for shift in (X, Z):
    assert compose(g, shift) == compose(shift, g)
for shift in (X, Y, Z, g):
    assert theta(shift) == theta(q)
for n in range(1, 9):
    end = power(g, n)[0].subs(x, 0)
    period = s.integrate(theta(q)[2], (z, 0, 1), (x, 0, end))
    assert period == s.Rational(n, 8)
    assert s.denom(period) == 8//gcd(n, 8)
print("Explicit invariant form, winding and eighth periods on the test bundle passed.")
