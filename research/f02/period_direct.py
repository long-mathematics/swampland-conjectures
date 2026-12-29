"""Audit period_pairs.py by direct lattice and flux enumeration."""
from collections import Counter
from fractions import Fraction
from math import gcd

from period_pairs import grouped, spectrum, summarize
from torus_counts import counts, ideals
from torus_direct import flux_pairs, orbit


def reduced(a, b, c):
    """Primitive positive form for the oriented similarity class."""
    g = gcd(a, b, c)
    a, b, c = a//g, b//g, c//g
    while True:
        k = (a-b)//(2*a)
        b, c = b+2*a*k, c+b*k+a*k*k
        if a <= c:
            return a, abs(b) if a == c else b, c
        a, b, c = c, -b, a


def triangular(q, X):
    """Reduce tau from every Hermite representative. Do not use class fibers."""
    a, b, c = q
    D = 4*a*c-b*b
    if D % 3:
        L, J = (3, 0), (0, 3)
    elif a % 3:
        L, J = (1, (-a*b) % 3), (0, 3)
    else:
        L, J = (3, 0), (0, 1)

    def gram(x, y):
        m, n = x
        r, s = y
        return 2*c*m*r-b*(m*s+n*r)+2*a*n*s

    xx, yy, xy = gram(L, L)//2, gram(J, J)//2, gram(L, J)
    index = L[0]*J[1]-L[1]*J[0]
    t = D*index//9
    assert t*9 == D*index
    for u in range(1, X//t+1):
        for w in range(1, X//(u*t)+1):
            for v in range(w):
                # tau = (u L + v J)/(w J) in the complex realization
                A = yy*w*w
                B = -(2*yy*v+xy*u)*w
                C = xx*u*u+xy*u*v+yy*v*v
                assert 4*A*C-B*B == D*(index*u*w)**2
                yield u*w*t, reduced(A, B, C)


def direct(q, X):
    by_target = {}
    for n, z in triangular(q, X):
        by_target.setdefault(z, []).append(n)
    histogram = Counter()
    for (a, b, c), ns in by_target.items():
        hits = tuple(sorted(Counter(ns).items()))
        histogram[4*a*c-b*b, hits] += 1
    return histogram


def audit(X):
    classes = grouped(X)
    row_count, full_count = counts(X)
    checked = 0
    histogram = Counter()
    for D, source in classes.items():
        expected = spectrum(X, D, classes)
        assert sum(expected.values()) > 0
        for q in source:
            value = direct(q, X)
            assert value == expected, (q, value-expected, expected-value)
            checked += sum(value.values())
            assert sum(count*k for (_, hits), count in value.items()
                       for _, k in hits) == row_count[q]
            total = 0
            for (target, hits), count in value.items():
                N = sum(k for _, k in hits)
                if D in (3, 4) and target != D:
                    factor = 3 if D == 3 else 2
                    assert N % factor == 0
                    N //= factor
                total += N*count
                histogram[N] += count
            assert total == full_count[q]
    assert histogram == summarize(X)[4]
    assert max(histogram) == ideals(3, X)
    print("Only one orbit", histogram[1], "maximum", max(histogram),
          "sum of squares", sum(k*k*h for k, h in histogram.items()))
    print(X, len(row_count), "sources,", sum(row_count.values()), "lattices,",
          sum(full_count.values()), "flux orbits,", checked, "pairs")
    return checked


def period(q):
    a, b, c = q
    return Fraction(-b, 2*a), Fraction(c, a)


def eight_fluxes():
    """Compare actual period and charge keys from a separate eight-flux search."""
    S = set(flux_pairs())
    rows = set()
    full = set()
    for data in S:
        for both, out in [(False, rows), (True, full)]:
            group = set(orbit(*data, both=both))
            assert data in group and group <= S
            out.add(min(group))
    H = Counter((period(q), period(z), n) for qs in grouped(10).values()
                for q in qs for n, z in triangular(q, 10))
    assert H == Counter(d[:3] for d in rows)
    orbits = Counter(d[:3] for d in full)
    assert H.keys() == orbits.keys()
    for (u, s, n), k in H.items():
        factor = 3 if u == (Fraction(-1, 2), 1) else 2 if u == (0, 1) else 1
        assert k == orbits[u, s, n]*(1 if u == s else factor)
    assert len({d[:2] for d in S}) == 42
    assert (len(S), len(rows), len(full), len(H)) == (252, 108, 53, 50)
    print("Eight-flux comparison passed for all individual periods through 10")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in range(7, 400):
        assert ideals(3, n) > max(3*ideals(3, n//4), 2*ideals(2, n//4))
    eight_fluxes()
    assert audit(1000) == 495209
