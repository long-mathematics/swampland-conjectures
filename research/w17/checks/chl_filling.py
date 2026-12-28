"""Spin, lens and local metric tests for the CHL filling."""
from math import gcd
from fractions import Fraction

import sympy as sp


def odd_unit(a, m):
    assert m % 2 == 1 and m > 1 and gcd(a, m) == 1
    return next(i for i in (a % m, -a % m) if i % 2)


def resolve(m, r):
    sequence = [m]
    while True:
        assert m > r > 0 and gcd(r, m) == 1
        assert (1 + 1 + r - m) % 2 == 0
        sequence.append(r)
        if r == 1:
            break
        # Singular slice on the last nonzero sphere coordinate.
        assert gcd(m, r) == 1
        m, r = r, odd_unit(-m, r)
    return tuple(sequence)


for p in (5, 7):
    paths = set()
    for q in range(1, p):
        # Conjugate the last coordinate and put the weight-one entry last.
        old = [q, q, 1]
        new = [w * pow(q, -1, p) % p for w in old]
        assert new[:2] == [1, 1]
        paths.add(resolve(p, odd_unit(new[2], p)))
    assert paths == ({(5, 1), (5, 3, 1)} if p == 5
                     else {(7, 1), (7, 3, 1), (7, 5, 3, 1)})
    # Alternating boundary pairing and the two spin signs.
    assert sp.Matrix([[0, -48], [48, 0]]).det() % p
    basis = sp.Matrix([[1, 0], [1, 1]])  # (y,phi) from (u,v)
    assert basis.det() == 1
    assert list((sp.Matrix([[1, 1]]) * basis.inv()).applyfunc(lambda v: v % 2)) == [0, 1]
    assert basis.inv() * sp.Matrix([1, 1]) == sp.Matrix([1, 0])
    print("order", p, "lens reductions", sorted(paths))

# Compute the shape operator of the 2-torus independently of the circle formula.
r, Y = sp.symbols("r Y", positive=True)
f, H = (sp.Function(name)(r) for name in ("f", "H"))
metric = sp.Matrix([[f*f, H*f*f], [H*f*f, Y*Y + H*H*f*f]])
shape = sp.simplify(metric.inv() * metric.diff(r) / 2)
tr = sp.simplify(sp.trace(shape))
scalar = -2*tr.diff(r) - tr**2 - sp.trace(shape*shape)
assert sp.simplify(scalar + 2*f.diff(r, 2)/f + f**2*H.diff(r)**2/(2*Y**2)) == 0

# Check the leading neck terms and the strict plateau margin.
delta, t = sp.symbols("delta t", positive=True)
s = sp.sqrt(delta**2 + t**2)
leading = (1-s.diff(t)**2)*20/s**2 - 2*s.diff(t, 2)*5/s
assert sp.simplify(leading - 10*delta**2/s**4) == 0
assert 20*(1-Fraction(1, 100)) > 10*Fraction(6, 5)*Fraction(101, 100)
print("boundary and spin tests, sheared scalar curvature, neck margin passed")
