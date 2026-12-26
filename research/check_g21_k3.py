"""Finite checks for the elliptic curve times K3 argument, standard library only.

These test arithmetic implications, without assuming that the filtered modules
are all realized geometrically. Run with Python 3.9 or later.
"""

from collections import Counter
from math import gcd, isqrt

# Nonidentity fixed-set cardinalities, for element orders 2 through 8.
FIXED = {2: 8, 3: 6, 4: 4, 5: 4, 6: 2, 7: 3, 8: 2}


def ideals(trace):
    """Enumerate additive lattices I = <(u,0),(v,w)> stable under omega.

    A quotient of exponent e <= 8 makes e R a sublattice of I, so u,w <= 8.
    The HNF enumeration works directly with the annihilator, without searching
    generators or using primitive norm lists.
    """
    for u in range(1, 9):
        for w in range(1, 9):
            for v in range(u):
                def inside(a, b):
                    return b % w == 0 and (a - (b // w)*v) % u == 0

                # omega^2 = -1 + trace * omega.
                if not inside(0, u) or not inside(-w, v + trace*w):
                    continue
                f = gcd(u, v, w)
                e = u*w // f
                assert (w, u) == (f, e)
                if e <= 8 and (e == 1 or FIXED[e] % f == 0):
                    yield f, e


def reduced(D):
    """Count conjugate signs together, retaining all boundary cases."""
    assert D < 0
    for a in range(1, isqrt(-D // 3) + 1):
        for b in range(a + 1):
            c, remainder = divmod(b*b - D, 4*a)
            if remainder == 0 and a <= c and gcd(a, b, c) == 1:
                yield a, b, c


def main():
    modules = {
        0: [(1, 1), (1, 2), (1, 5), (1, 5), (2, 2), (2, 4), (3, 3), (4, 4)],
        -1: [(1, 1), (1, 3), (1, 7), (1, 7), (2, 2), (2, 6), (3, 3), (4, 4)],
    }
    forms = {
        -3: [(1, 1, 1)], -12: [(1, 0, 3)], -27: [(1, 1, 7)],
        -48: [(1, 0, 12), (3, 0, 4)], -4: [(1, 0, 1)],
        -16: [(1, 0, 4)], -36: [(1, 0, 9), (2, 2, 5)],
        -64: [(1, 0, 16), (4, 4, 5)],
    }
    for trace, expected in modules.items():
        actual = Counter(ideals(trace))
        assert actual == Counter(expected)
        print("omega trace", trace, "surviving ideals", sorted(actual.elements()))
        assert max(f for f, e in actual) == 4
    for D, expected in forms.items():
        actual = list(reduced(D))
        assert actual == expected and all(b in (0, a) or a == c for a, b, c in actual)
        print("D", D, "reduced up to sign", actual)
    for D, interior in [(-108, (4, 2, 7)), (-196, (5, 2, 10))]:
        a, b, c = interior
        assert interior in reduced(D) and 0 < b < a < c
        print("outside bound", D, "interior form", interior)


if __name__ == "__main__":
    main()
