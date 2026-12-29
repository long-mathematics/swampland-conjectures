"""Global orientation corrections for an elementary (1,8) polarized lattice."""
from itertools import product, permutations
from math import gcd


def order(x):
    return 8//gcd(8, *x)


def pair(x, y):
    return (x[0]*y[1]-x[1]*y[0]+8*(x[2]*y[3]-x[3]*y[2]))


def det4(x, y, z, t):
    mat = x, y, z, t
    terms = []
    for ii in permutations(range(4)):
        v = (-1)**sum(i > j for p, i in enumerate(ii) for j in ii[p+1:])
        for row, j in zip(mat, ii):
            v *= row[j]
        terms.append(v)
    return sum(terms)


basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
H = list(product([0], [0], range(8), range(8)))
S = list(product((0, 4), repeat=4))
allowed = [x for x in S if all(pair(x, e) % 8 == 0 for e in basis)]
assert set(allowed) == set(S) & set(H) and len(allowed) == 4
count = 0
for g in H:
    r = order(g)
    if r < 4:
        continue
    for z in allowed:
        for sign in (1, -1):
            eff = tuple((sign*a+b) % 8 for a, b in zip(g, z))
            assert eff in H and order(eff) == r
            w = next(v for v in H
                     if order([det4(eff, v, *basis[:2])]) == r)
            for m in range(1, 25):
                x, y = (1, 0, 1, 0), (2, m-8, 0, 1)
                assert pair(x, y) == m
                val = det4(eff, w, x, y)
                assert (val % 8 == 0) == (m % r == 0)
                # The ruling sign is arbitrary, but multiplied by the degree.
                for eps in (0, 4):
                    assert ((8*m//r+m*eps) % 8 == 0) == (m % r == 0)
            count += 1
assert count == 60*4*2

# If a correction could leave the polarization kernel, this fails on the
# abstract lattice. No claim that this two-plane is realized by an actual curve.
g, z = (0, 0, 1, 0), (4, 0, 0, 0)
x, y = (4, 0, 1, 0), (0, 1, 0, 0)
assert z not in allowed and pair(x, y) == 4
for v in basis:
    assert (det4(g, v, x, y)+det4(z, v, x, y)) % 8 == 0
assert det4(g, basis[3], x, y) % 8 == 4
print("All 480 corrected shifts and the off-kernel cancellation passed.")
