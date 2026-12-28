"""Spin lifts and p1/4 on all weighted lens interfaces through order seven."""
from itertools import permutations, product
from math import gcd
from functools import lru_cache
from collections import Counter


def units(n):
    return [i for i in range(1, n) if gcd(i, n) == 1]


def choices(n):
    return [(1, 1, r, s) for r, s in product(range(1-n, n), repeat=2)
            if gcd(r, n) == gcd(s, n) == gcd(r, s) == 1
            and (r+s-n) % 2 == 0]


def quarter(outer, n):
    q = sum(i*i for i in outer)+n*n
    assert q % 4 == 0
    return q//4


def spin_matches(n, inherited, child, a):
    if n % 2:
        return True
    ell = [(v-a*u)//n for u, v in zip(inherited, child)]
    return sum(ell) % 2 == 0


counts = Counter()
mismatches_without_spin = Counter()


@lru_cache(None)
def descend(m, parent):
    coeff = quarter(parent, m)
    for axis in (2, 3):
        n = abs(parent[axis])
        assert n < m
        if n == 1:
            continue
        alpha = (1, 1, parent[5-axis], -m)
        assert all(gcd(z, n) == 1 for z in alpha)
        assert quarter(alpha, n) == coeff
        available = choices(n)
        for a in units(n):
            for perm in set(permutations(alpha)):
                for signs in product((-1, 1), repeat=4):
                    inherited = tuple(s*u for s, u in zip(signs, perm))
                    options = [c for c in available if all(
                        (z-a*w) % n == 0 for z, w in zip(c, inherited))]
                    if not options:
                        continue
                    matched = []
                    for child in options:
                        if spin_matches(n, inherited, child, a):
                            assert (quarter(child, n)-a*a*coeff) % n == 0
                            matched.append(child)
                            counts[m, n] += 1
                            descend(n, child)
                        elif (quarter(child, n)-a*a*coeff) % n:
                            mismatches_without_spin[n] += 1
                    if n % 2 == 0:
                        # Both boundary spins can be implemented.
                        assert matched and len(matched) < len(options)
                    else:
                        assert matched == options
        # At least one identification always exists, even when sorting the
        # signed representatives without any generator change.
        good = False
        for signs in product((-1, 1), repeat=2):
            vals = (1, 1, signs[0]*alpha[2], signs[1]*alpha[3])
            if any(all((z-w) % n == 0 for z, w in zip(c, vals))
                   and spin_matches(n, vals, c, 1) for c in available):
                good = True
        assert good


for p in (5, 7):
    for j, d in product(units(p), repeat=2):
        a = pow(d, -1, p)
        residues = (1, 1, a, -j*a)
        options = [c for c in choices(p) if all((c[i]-residues[i]) % p == 0
                                                or (c[i]+residues[i]) % p == 0
                                                for i in range(4))]
        assert options
        for w in options:
            descend(p, w)
assert counts[7, 6] and counts[7, 4] and counts[5, 2]
assert mismatches_without_spin[4] > 0
print("matched spin identifications by orders", sorted(counts.items()))
print("wrong-spin nonmatching halves observed", dict(mismatches_without_spin))
