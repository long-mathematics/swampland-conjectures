"""One-modulus cubic approximation of 2612.36249v1 section 4, at W=0."""
from collections import Counter
from functools import cache
from math import gcd, isqrt, lcm
import sys

from period_direct import reduced
from period_pairs import fibers, primes, split
from torus_counts import divisors

BOUND = lcm(*range(1, 25))


def lattice(B, C):
    """Return r,d such that admissible rows are r times <U,d>."""
    r = (2 if C % 2 else 1)*(3 if C % 3 or B % 3 else 1)
    d = (2 if not C % 2 and B % 2 else 1)*(3 if C % 3 == B % 3 == 0 else 1)
    return r, d


def orders():
    """Check all mod-six conditions and their indices."""
    for A in range(6):
        for B in range(6):
            for C in range(6):
                if gcd(A, B, C, 6) != 1:
                    continue
                r, d = lattice(B, C)
                for j in range(6):
                    for k in range(6):
                        ok = ((B*j+A*k) % 3 == (C*j+B*k) % 6 == C*k % 6 == 0)
                        assert ok == (j % r == k % (r*d) == 0)


def sources(Y):
    """All reduced sources in the width-six strip and at height at least one."""
    for A in range(1, 1+isqrt(6*Y//4)):
        for B in range(-6*A+1, 6*A+1):
            for C in range(A+(B*B+4*A-1)//(4*A), (6*Y+B*B)//(4*A)+1):
                if gcd(A, B, C) != 1:
                    continue
                D = 4*A*C-B*B
                r, d = lattice(B, C)
                assert D*r*r*d % 18 == 0
                t = D*r*r*d//18
                if t <= Y:
                    yield (A, B, C), D, t, d


def magnitude(q):
    a, b, c = q
    return 4*a*c-b*b


def targets(q, d, V):
    """Use all triangular bases. The common scalar r cancels in the ratio."""
    a, b, c = q
    for u in range(1, V+1):
        for w in range(1, V//u+1):
            for v in range(w):
                yield u*w, reduced(a*d*d*w*w, b*d*u*w-2*a*d*d*v*w,
                                   c*u*u-b*d*u*v+a*d*d*v*v)


def extend(q, ratio):
    """Represent O_s J by an oriented reduced form. The input ratio is g/s."""
    a, b, c = q
    for p in primes(ratio):
        while ratio % p == 0:
            if a % p == 0:
                a, b, c = c, -b, a
            assert a % p
            if p == 2:
                k = c % 2
            else:
                k = (-b*pow(2*a, -1, p)) % p
            b, c = b+2*a*k, c+b*k+a*k*k
            assert b % p == c % (p*p) == 0
            b //= p
            c //= p*p
            ratio //= p
    assert ratio == 1
    return reduced(a, b, c)


@cache
def lift_count(delta, s, n):
    return sum(fibers(delta, s, k) for k in range(1, n+1) if gcd(k, BOUND//s) == 1)


def check_minima(Y, first):
    predicted = Counter()
    observed = Counter()
    low = Counter()
    for q, (N, f) in first.items():
        delta, g = split(magnitude(q))
        assert f <= 24 and delta*g*f <= 6*N <= 24*delta*g
        s = gcd(g, BOUND)
        observed[delta] += 1
        low[f] += 1
        if g == s:
            predicted[delta] += lift_count(delta, g, Y//N)
        else:
            target = extend(q, g//s)
            assert magnitude(target) == delta*s*s
            assert N == (g//s)*first[target][0]
    assert observed == predicted
    print("Least multiplier conductors among minimizers", sorted(low.items()))
    return observed


def tally(Y, plot=False):
    prefix = divisors(Y)
    first = {}
    rows = pairs = periods = 0
    for q, D, t, d in sources(Y):
        if plot and D > 36*q[0]**2:
            continue
        V = Y//t
        delta, b = split(D)
        f = b//3 if d % 3 == 0 and b % 3 == 0 else b
        a, h, c = q
        assert magnitude(reduced(a*d*d, h*d, c)) == delta*f*f
        found = set()
        periods += 1
        count = 0
        for n, z in targets(q, d, V):
            count += 1
            found.add(z)
            value = n*t, f
            if z not in first or value < first[z]:
                first[z] = value
        assert count == prefix[V]
        pairs += len(found)
        rows += count
    result = periods, rows, pairs, len(first)
    print(Y, "spatial periods, orbits, pairs, axiodilatons", *result)
    return result, None if plot else check_minima(Y, first)


def check_table():
    # Calabi-Yau N_flux column in tenths of one percent. No upper height cut.
    data = [(1, 181), (2, 78), (3, 354), (5, 15), (6, 98), (7, 24), (11, 8),
            (15, 62), (21, 10), (23, 4), (30, 8), (39, 20), (51, 5), (87, 6)]
    result, counts = tally(2000)
    assert result == (86505, 7875976, 4503774, 1507859)
    assert len(counts) == 1064
    for m, expected in data:
        v = counts[m if m % 4 == 3 else 4*m]
        assert 2*abs(1000*v-expected*result[-1]) < result[-1]
        print(m, v, f"{expected//10}.{expected%10}%")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    orders()
    for cutoff in (10, 100, 500):
        tally(cutoff)
    check_table()
    if "--plot" in sys.argv:
        assert tally(2000, plot=True)[0] == (58454, 7120183, 3883707, 1383224)
