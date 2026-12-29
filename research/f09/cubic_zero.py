"""Sharp W=0 spatial and axiodilaton heights in the one-modulus cubic model."""
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"f02"))
from cubic_periods import lattice, magnitude, reduced, sources, targets
from period_pairs import primes


def minimum(a, b, c, d):
    """A times the squared shortest length of <U,d>, without form reduction."""
    D = 4*a*c-b*b
    value = a*d*d
    for j in range(1, isqrt(4*a*value//D)+1):
        k = (b*j)//(2*a*d)
        for l in (k, k+1):
            value = min(value, a*d*d*l*l-b*j*d*l+c*j*j)
    assert value > 0
    return value


def fixed_odd(t):
    """Best squared ratio (Im tau / N)^2 at odd source charge t."""
    assert t % 8 in (5, 7)
    D, d, r = (3*t, 6, 1) if t % 8 == 5 else (t, 2, 3)
    value = d*d
    if D < 4*d**4:
        for a in range(1, isqrt(D//4)+1):
            for b in range(-6*a+1, 6*a+1):
                c, rem = divmod(D+b*b, 4*a)
                if rem or gcd(a, b, c) != 1 or lattice(b, c) != (r, d):
                    continue
                value = min(value, minimum(a, b, c, d))
    return Q(81, D*r**4*value**2)


def maximum_square(N):
    if N % 2 == 0:
        return Q(3*N*N, 4)
    return N*N*max((fixed_odd(p) for p in primes(N) if p % 8 in (5, 7)),
                   default=Q(0))


def prime_test():
    for t in range(1, 1729, 2):
        if t % 8 in (5, 7):
            assert fixed_odd(t)*t*t <= maximum_square(t)
    print("Odd source comparison through t=1728 passed")


def audit(Y):
    heights = {}
    by_N = [Q(0)]*(Y+1)
    for (a, b, c), D, t, d in sources(Y):
        r, _ = lattice(b, c)
        v = minimum(a, b, c, d)
        q = reduced(a*d*d, b*d, c)
        mu = Q(magnitude(q), 4*q[0]**2*t*t)
        assert mu == Q(81, D*r**4*v*v)
        assert t >= 2
        if t % 2:
            assert t % 8 in (5, 7)
            heights[t] = max(mu, heights.get(t, 0))
        for N in range(t, Y+1, t):
            by_N[N] = max(by_N[N], mu*N*N)
    for t in range(1, Y+1):
        if t % 8 in (5, 7):
            assert fixed_odd(t) == heights[t]
        assert maximum_square(t) == by_N[t]
    print("All charge maxima through", Y, "passed")


def small_cuts(Y):
    maxima = [Q(0)]*(Y+1)
    simultaneous = [Y+1]*3
    for q, D, t, d in sources(Y):
        for n, target in targets(q, d, Y//t):
            N = n*t
            y2 = Q(magnitude(target), 4*target[0]**2)
            maxima[N] = max(maxima[N], y2)
            for k in (1, 2):
                if y2 >= k*k and D >= 4*q[0]**2*k*k:
                    simultaneous[k] = min(simultaneous[k], N)
    assert all(maxima[n] == maximum_square(n) for n in range(1, Y+1))
    assert simultaneous[1:] == [2, 8]
    print("Triangular enumeration through", Y, "and small height thresholds passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    prime_test()
    audit(2000)
    small_cuts(100)
