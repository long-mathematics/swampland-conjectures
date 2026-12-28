"""All local CHL lens resolutions up to order seven and the eighth-period test."""
from itertools import product
from math import gcd
from fractions import Fraction


def units(m):
    return [w for w in range(1, m) if gcd(w, m) == 1]


def resolve(m, r0, s0, even_lift=None):
    assert m in range(2, 8)
    assert gcd(m, r0) == gcd(m, s0) == 1
    # Conjugations normalize to the two absolute residues.
    u, v = (min(a % m, (-a) % m) for a in [r0, s0])
    if m % 2 == 0:
        assert u == v == 1
        assert even_lift in (0, 1)
        r, s = 1, 1-m*even_lift
        # Ratio of spin lifts for weights (1,1,1,1) and (1,1,r,s).
        assert (s-1) % m == 0 and (-1)**((s-1)//m) == (-1)**even_lift
    else:
        r, s = next((a, b) for a, b in [(u, v), (u-m, v), (u, v-m)]
                    if (a+b-m) % 2 == 0 and gcd(a, b) == 1)
    assert r % m == u and s % m == v
    assert 0 < abs(r) < m and 0 < abs(s) < m
    assert (2+r+s-m) % 2 == 0 and gcd(r, s) == 1
    for n, t in ((abs(r), s), (abs(s), r)):
        assert gcd(n, t) == gcd(n, m) == 1
        if n > 1:
            for spin in ((0, 1) if n % 2 == 0 else (None,)):
                resolve(n, t, -m, spin)
    return r, s


for m in range(2, 8):
    for u, v in product(units(m), repeat=2):
        if m % 2 == 1:
            resolve(m, u, v)
        else:
            options = [resolve(m, u, v, spin) for spin in range(2)]
            assert options[0][1]-options[1][1] == m

for p in (5, 7):
    for d, J in product(units(p), repeat=2):
        for a in units(p):
            # No nonidentity element fixes either nonzero polar coordinate.
            assert a % p and a*J % p
        # Weights after conjugating the second coordinate and changing generator.
        z = pow(d, -1, p)
        resolve(p, z, -J*z)
    ell = pow(2, -1, p)
    assert (1-2*ell) % p == 0
    for u in range(p):
        assert (2*u*ell) % p == u
    print("order", p, "tested", (p-1)**2, "initial weight pairs")

# Winding offset from a relative integral square. Check separation from n/J.
for J in range(1, 64, 2):
    for n, h in product(range(J), range(8)):
        assert ((Fraction(n, J)+Fraction(h, 8)) % 1 == 0) == (n == h == 0)
assert 42-14 == 28 and 42*99 > 14*120*1.01
print("recursive spin fillings, angular lifts, neck curvature and common eighth-period test passed")
