"""Finite certificates for G21 abelian-linear-part quotient theorem.

Python 3 standard library only. Run without -O. The proof of the
reduction to these finite checks is in GRAVIPHOTON-ABELIAN.md.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm


def check_cyclic_characters():
    # Orders with phi(m) <= 6 and m > 2 (see proof).
    orders = (3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 18)
    roots = sorted(Fraction(k, m) for m in orders
                   for k in range(1, m) if gcd(k, m) == 1)
    cases = {}
    for v in combinations_with_replacement(roots, 3):
        if sum(v).denominator != 1:
            continue
        if any((a+b).denominator == 1 for a in v for b in v):
            continue
        counts = Counter(v + tuple(1-a for a in v))
        if any(counts.get(Fraction(k, a.denominator), 0) != n
               for a, n in counts.items()
               for k in range(1, a.denominator)
               if gcd(k, a.denominator) == 1):
            continue
        m = lcm(*(a.denominator for a in v))
        cases.setdefault(m, set()).add(tuple(int(m*a) for a in v))
    expected = {
        3: {(1,1,1), (2,2,2)},
        6: {(1,1,4), (2,5,5)},
        7: {(1,2,4), (3,5,6)},
        8: {(1,2,5), (3,6,7)},
        12: {(1,4,7), (5,8,11)},
    }
    assert cases == expected
    print("cyclic character triples:", sum(map(len, cases.values())), cases)


# Elements of F_2^6 are encoded by integers; group operation is XOR.
def subspaces(n):
    layer = {frozenset({0})}
    out = set(layer)
    for _ in range(n):
        layer = {U | frozenset(v ^ u for u in U)
                 for U in layer for v in range(1, 1 << n) if v not in U}
        out |= layer
    return out


def from_bits(w):
    return tuple((w >> j) & 1 for j in range(6))


def to_bits(v):
    return sum((x % 2) << j for j, x in enumerate(v))


def add(a, b):
    return tuple((x+y) % 4 for x, y in zip(a,b))


def sub(a, b):
    return tuple((x-y) % 4 for x, y in zip(a,b))


def rot(v, k):
    """Multiply the three Gaussian coordinates by i**k_j, mod 4."""
    result = []
    for a,b,j in zip(v[::2], v[1::2], k):
        result.extend(((a,b), (-b,a), (-a,-b), (b,-a))[j % 4])
    return tuple(x % 4 for x in result)


def conj(v):
    return tuple(x if j % 2 == 0 else (-x) % 4
                 for j,x in enumerate(v))


def check_gaussian_affine():
    # Full diagonal determinant-one mu_4^2. The proof rules out every
    # proper subgroup when the three character orders are all four.
    g = (1,1,2)    # diag(i,i,-1)
    h = (0,1,3)    # diag(1,i,-i)
    hi = tuple(-x for x in h)
    zero = (0,)*6
    vectors = tuple(product(range(4), repeat=6))
    allS = subspaces(6)
    assert len(allS) == 2825
    admissible = [S for S in allS
                  if all({(x >> (2*j)) & 3 for x in S} == {0,1,2,3}
                         for j in range(3))
                  and all(to_bits(rot(from_bits(w), a)) in S
                          for w in S for a in (g,h))]
    assert sorted(map(len, admissible)) == [8,8,16,32,32,32,32,64]
    num = 0
    for S in admissible:
        # L is inverse image of S in P modulo 2P. A point v/2 mod L
        # has v modulo 4P and then modulo 2L/4P = 2S.
        TS = {tuple(2*x for x in from_bits(w)) for w in S}
        def red(v):
            return min(add(v,w) for w in TS)

        M = {red(v) for v in vectors if sub(v,rot(v,g)) in TS}
        assert len(M) == 16  # Norm(1-i)^2 Norm(2)
        im = {red(sub(rot(v,hi),v)) for v in M}
        for b in M:
            # The affine h has order four iff sum h^j b = 0.
            norm = zero
            for j in range(4):
                norm = add(norm,rot(b,tuple(j*x for x in h)))
            if norm not in TS:
                continue
            num += 1
            # C(z)=bar(z)+t, t in M, should conjugate h to h^{-1}.
            # Check bar(b)+h^{-1}b in (h^{-1}-1)M.
            target = red(add(conj(b),rot(b,hi)))
            assert target in im
            # Independent direct witness verification, not just membership.
            assert any(red(sub(add(conj(b),t),
                               sub(rot(t,hi),rot(b,hi)))) == zero
                       for t in M)
    assert num == 128
    print("Gaussian affine case:", len(admissible), "lattices,",
          num, "normalized cocycles: all pass")


if __name__ == "__main__":
    check_cyclic_characters()
    check_gaussian_affine()
