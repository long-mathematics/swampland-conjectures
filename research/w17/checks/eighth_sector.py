"""Orientation reversal and a cell cut with translated boundary cancellation."""
from fractions import Fraction
from itertools import product
from collections import Counter

# For an orientation reversal c_L(gP)-c_L(P)=0 and
# 8(c_R(gP)-c_R(P))=0 in R/Z. Work modulo sixteen.
for l, r in product(range(16), repeat=2):
    if (-2*l) % 16 == 0 and (-16*r) % 16 == 0:
        assert not (l+l) % 16 and not (16*r) % 16

# Square torus with a free Z/4 times Z/2 action, one fundamental rectangle.
# Oriented edges are indexed by (tail_x, tail_y, axis).
def square(x, y):
    return {(x, y, 0): 1, ((x+1) % 4, y, 1): 1,
            (x, (y+1) % 2, 0): -1, (x, y, 1): -1}


def boundary(edges):
    v = Counter()
    for (x, y, direction), a in edges.items():
        v[x, y] -= a
        v[(x+1-direction) % 4, (y+direction) % 2] += a
    return {k: c for k, c in v.items() if c}


def average(edges):
    v = Counter()
    for i, j in product(range(4), range(2)):
        for (x, y, d), a in edges.items():
            v[(x+i) % 4, (y+j) % 2, d] += a
    return {k: c for k, c in v.items() if c}


cut = square(0, 0)
assert not boundary(cut) and not average(cut)
assert all(boundary({edge: value}) for edge, value in cut.items())
assert 2*Fraction(1, 8) == Fraction(1, 4)
# A noncongruent cellular control. Trivial homology alone gives no orbit
# cancellation if the group sees different horizontal edge orbits.
def half_average(edges):
    v = Counter()
    for i in range(4):
        for (x, y, d), a in edges.items():
            v[(x+i) % 4, y, d] += a
    return {k: c for k, c in v.items() if c}


assert half_average(cut) and not boundary(half_average(cut))
print("Reversing stabilizers, closed seams and two different averaged currents passed.")
