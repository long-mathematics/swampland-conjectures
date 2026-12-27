"""Finite checks on the toroidal lifts and constants in W17-NARAIN-JUMP.md."""

from fractions import Fraction as Q
from itertools import product
from math import factorial


def narain():
    # Combined lift a*m+b*(W-m) + K. Allow K shifts in both labels.
    seen = set()
    for a, b, c, d, h, l in product(range(3), repeat=6):
        q = (c-Q(a, 3), d-Q(a, 3))
        w = (b-h, h+3*l)
        dq = (-2*q[0]-q[1], q[0]-q[1])
        dw = (-w[0]-w[1], w[0]-2*w[1])
        assert all(x.denominator == 1 for x in dq) and sum(dw) % 3 == 0
        residue = ((dq[0]-dq[1]) % 3, dw[1] % 3)
        assert residue == (a, b)
        seen.add(residue)
        # m.(W-m) = -5/3. Check evenness of the entire Narain lift.
        assert (a*a+b*b+Q(-5*a*b, 3)+sum(x*y for x, y in zip(q, w))) % 1 == 0
    assert len(seen) == 9


def holonomy():
    for e in (-1, 1):
        vals = (k-Q(e, 3) for k in range(-9, 10))
        assert min(abs(v)-e*v/3 for v in vals) == Q(4, 9)
    # Barycentric second moments on a triangle with two unit
    # vertices at angle pi/3. Circumradius squared L2^2/3, two axes.
    moment = sum(Q(2*factorial(i)*factorial(2-i), factorial(4)) for i in range(3))
    assert moment/6 == Q(5, 72)


if __name__ == "__main__":
    narain()
    holonomy()
    print("Narain mismatch, Wilson holonomy and hexagon moments passed")
