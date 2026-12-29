"""Orders of the orbit character on smooth and pinched vertical supports."""
from itertools import product
from math import gcd
from collections import Counter


def order(n):
    return 8//gcd(n, 8)


def wedge4(x, y, uv):
    # Coordinates of uv are 01,02,03,12,13,23 in exterior powers of Z^4.
    a, b, c, d = x
    e, f, g, h = y
    A, B, C, D, E, F = uv
    return ((a*f-b*e)*F - (a*g-c*e)*E + (a*h-d*e)*D
            + (b*g-c*f)*C - (b*h-d*f)*B + (c*h-d*g)*A)


def value(x, loop, cycle):
    return wedge4((0, 0, *x), (0, 0, *loop), cycle)


V = list(product(range(8), repeat=2))
counts = Counter()
for a, b in V:
    r = 8//gcd(a, b, 8)
    counts[r] += 1
    loop = next((u, v) for u, v in V if order(a*v-b*u) == r)
    for m, d in product(range(1, 33), range(-4, 9)):
        k = m-8*d
        # Vary all four extra coordinates individually.
        for i in range(5):
            mixed = [j+2 if i == j else 0 for j in range(4)]
            val = value((a, b), loop, [k, *mixed, d])
            pinched = k*(a*loop[1]-b*loop[0])
            assert (val-pinched) % 8 == 0
            assert order(val) == r//gcd(r, m)
            assert (val % 8 != 0) == (m % r != 0)
            assert all((val+t) % 8 for t in (0, 4)) == (2*m % r != 0)
        if r == 8:
            assert (val % 4 != 0 and m % 2 == 0) == (m % 4 == 2)
assert counts == {1: 1, 2: 3, 4: 12, 8: 48}
print("All 64 shifts, mixed classes, sign twists and scroll lifts passed.")
