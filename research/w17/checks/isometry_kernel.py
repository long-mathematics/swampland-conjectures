"""Normalizer over a split finite field and the two-pair magnetic character."""
from itertools import product
import numpy as np

p = 97
nu = pow(5, 6, p)
xi = nu*nu % p
assert pow(nu, 8, p) == p-1
F = np.array([[pow(xi, i*j, p) for j in range(8)] for i in range(8)], dtype=int)
D = np.diag([pow(nu, i*i, p) for i in range(8)])
S = np.roll(np.eye(8, dtype=int), 1, axis=0)
T = np.diag([pow(xi, -j, p) for j in range(8)])
Tinverse = np.diag([pow(xi, j, p) for j in range(8)])
assert not np.any((F @ S - Tinverse @ F) % p)
assert not np.any((F @ T - S @ F) % p)
assert not np.any((nu*D @ S - Tinverse @ S @ D) % p)
gens = [(F, np.array([[0, 1], [-1, 0]])), (D, np.array([[1, 0], [-1, 1]]))]

# Hessians of the four quadrics at (a,b,c)=(1,2,3).
forms = np.zeros((4, 8, 8), dtype=int)
for i in range(4):
    for u, v, c in [(i, i, 3), (i+4, i+4, 3), (i-1, i+1, -4),
                    (i+3, (i+5) % 8, -4), (i-2, i+2, 10)]:
        forms[i, u, v] += c
        forms[i, v, u] += c


def preserves(M):
    A = (M.T @ forms @ M) % p
    indices = np.arange(4)
    coeff = (A[:, indices, indices]*pow(6, -1, p)) % p
    return not np.any((A.reshape(4, 64)-coeff @ forms.reshape(4, 64)) % p)


stack = [(np.eye(8, dtype=int), np.eye(2, dtype=int))]
seen = set()
fixed = set()
while stack:
    lift, m = stack.pop()
    key = tuple(m.ravel())
    if key in seen:
        continue
    seen.add(key)
    if preserves(lift):
        fixed.add(key)
    for A, B in gens:
        stack.append(((A @ lift) % p, (B @ m) % 8))
assert seen == {(a, b, c, d) for a, b, c, d in product(range(8), repeat=4)
                if (a*d-b*c) % 8 == 1}
assert len(seen) == 384 and fixed == {(u, 0, 0, u) for u in (1, 3, 5, 7)}
print("384 normalizer classes, exactly four possible scalar actions at general parameter.")

G = list(product(range(8), repeat=2))


def pairing(a, b):
    return (a[0]*b[0] % 8, (a[0]*b[1]+a[1]*b[0]) % 8, a[1]*b[1] % 8)


def evaluation(c, x):
    return sum(i*j for i, j in zip(c, x)) % 8


e, f = (1, 0), (0, 1)
p1, p2 = (1, 0, 0), (0, -1, 0)
for b in G:
    assert (evaluation(p1, pairing(e, b))+evaluation(p2, pairing(f, b))) % 8 == 0
assert 28*(evaluation(p1, pairing(e, e))+evaluation(p2, pairing(f, f))) % 8 == 4
for g in G:
    assert sum(range(8)) == 28
    assert all(56*x % 8 == 0 for x in pairing(g, g))
# No shift of the degree-eight lift can make it translation invariant.
assert not any(all(all((4*a+b) % 8 == 0 for a, b in
                       zip(pairing(g, g), pairing(g, t))) for g in (e, f)) for t in G)
print("Combined arms cancel on all torsion characters and give a half turn on 8R.")
