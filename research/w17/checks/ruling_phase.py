"""Torsion characters on each elliptic family and their flat cochain complexes."""
from collections import Counter
from itertools import product
from math import gcd
import sympy as s

G = tuple(product(range(8), repeat=2))


def order(x):
    return 8//gcd(8, *x)


def restrict(M, x):
    a, b, c, d = M
    # Identification with the translated torsion point followed by Poincare duality.
    return (-(c*x[0]+d*x[1]) % 8, (a*x[0]+b*x[1]) % 8)


def dim(a, b):
    # Exact ranks using the eighth cyclotomic field.
    K = s.QQ.cyclotomic_field(8)
    t = K.unit
    u, v = t**a-K.one, t**b-K.one
    assert -v*u+u*v == K.zero
    rank = int(u != K.zero or v != K.zero)
    return 1-rank, 2-2*rank, 1-rank


dims = {g: dim(*g) for g in G}
assert dims[0, 0] == (1, 2, 1)
assert all(dims[x] == (0, 0, 0) for x in G if order(x) > 1)
assert Counter(map(order, G)) == {1: 1, 2: 3, 4: 12, 8: 48}
matrices = [M for M in product(range(8), repeat=4)
            if (M[0]*M[3]-M[1]*M[2]) % 2]
assert len(matrices) == 1536
for M in matrices:
    phi = {g: restrict(M, g) for g in G}
    assert set(phi.values()) == set(G)
    assert all(order(g) == order(phi[g]) for g in G)
    assert sum(sum(dims[p]) for p in phi.values()) == 4
print("All 1536 identifications with elliptic eight-torsion preserve the exact order.")

# Even independently chosen initial characters can rescue at most eight
# discrete shifts. Give a saturating example with eight distinct primitive shifts.
hits = Counter()
targets = [g for g in G if order(g) == 8][:8]
for M, goal in zip(matrices, targets):
    x, y = restrict(M, goal)
    for g in G:
        a, b = restrict(M, g)
        if sum(dims[(a-x) % 8, (b-y) % 8]):
            hits[g] += 1
assert hits == Counter(targets)
assert len(set(G)-hits.keys()) == 56
assert sum(order(g) == 8 for g in set(G)-hits.keys()) == 40
print("Eight arbitrary reference lines leave at least 56 empty twists, 40 primitive.")
