"""Enclose the projected constants with outward rounding. See period-mass.md."""
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
from subprocess import check_output
import sys

from period_pairs import grouped, primes, split, symbol, units
from torus_bounds import constants, outward, pi_bounds


def table(binary, T, P):
    fields = check_output([str(Path(binary).resolve()), str(T), str(P)])
    t, p, count, n, S, a, b, u, v, h, j, x, y = map(int, fields.split())
    ps = [r for r in range(2, P+1) if primes(r) == [r]]
    assert (t, p, count) == (T, P, len(ps))
    return n, ps, Q(a, S), Q(b, S), Q(u, S), Q(v, S), Q(h, S), Q(j, S), Q(x, S), Q(y, S)


def cross_check(binary):
    """Small case by rational sums and a separate enumeration."""
    T = 1000
    n, ps, a, b, u, v, h1, h2, t1, t2 = table(binary, T, 61)
    forms = grouped(T)
    assert n == sum(map(len, forms.values())) == 10312
    raw, mass, coeff, tau = Q(), Q(), Q(), Q()
    for D, rows in forms.items():
        delta, r = split(D)
        f = r//gcd(r, 3)
        L = prod(1-Q(symbol(delta, p), p*p) for p in ps if f % p)
        weight = Q(len(rows), (D//gcd(D, 3))**2)
        raw += weight
        if r == 1:
            tau += weight*L/(2*units(D))
        for e in range(1, f+1):
            if f % e:
                continue
            m = f//e
            phi = sum(gcd(k, m) == 1 for k in range(1, m+1))
            E = delta*e*e
            H = sum(Q(1, A*A) for A, _, _ in forms[E])
            term = weight*L*Q(phi, 2*m**3*units(E))
            mass += term*H
            coeff += term*Q(len(forms[E]), E*units(D)**2)
    assert a <= raw <= b and u <= mass <= v
    assert h1 <= coeff <= h2 and t1 <= tau <= t2
    print("Rational finite-sum comparison passed")


def root(n):
    lo, hi = 0, 1
    while hi**3 <= n:
        hi *= 2
    while hi > lo+1:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    assert lo**3 <= n < (lo+1)**3
    return lo


def certify(binary):
    cross_check(binary)
    T, P = 1000000, 15000
    n, ps, a, b, u, v, h1, h2, t1, t2 = table(binary, T, P)
    assert n == 332433714
    p, q = pi_bounds()
    # Euler tail and the full weight of sources beyond T.
    tail = q*q/6*prod(1-Q(1, r*r) for r in ps)
    assert 1 < tail < Q(10000064, 10000000)
    (f_lo, f_hi), (r, s) = constants(720, 0)
    rem_lo, rem_hi = 12*r/q**2-b, 12*s/p**2-a
    assert 0 < rem_lo <= rem_hi < Q(11, 10000)
    # zeta(4/3) above, zeta(8/3) below, using rational cube-root enclosures.
    W = 10**9
    z4 = 1+sum(Q(W, root(i**4*W**3)) for i in range(1, 28))
    z8 = sum(Q(W, root(i**8*W**3)+1) for i in range(1, 28))
    assert z4 < Q(361, 100) and z8 > Q(128, 100)
    j = root(T*W**3//12)
    delta = 15/(2*p*p)*z4*z4/z8*Q(W, j)
    assert 0 < delta < Q(18, 100)
    lo = u/tail + (15/(2*q*q)-delta)*rem_lo
    hi = v*tail + 15/(2*p*p)*rem_hi
    print("Finite forms", n, "primes", len(ps))
    print("Weight beyond cutoff", outward(rem_lo, rem_hi))
    print("Leading coefficient", outward(lo, hi))
    print("Ratio to flux-orbit coefficient", outward(lo/f_hi, hi/f_lo))
    # 36^(-1/3) < 1/3 gives the tail bound for H_* / pi^2.
    h_lo = p*p*h1/tail
    h_hi = q*q*(h2*tail + delta*rem_hi/3)
    print("Multiplicity coefficient H_*", outward(h_lo, h_hi))
    print("Variance coefficient", outward(2*h_lo/hi, 2*h_hi/lo))
    t_lo, t_hi = t1/tail, t2*tail + 15/(2*p*p)*rem_hi
    print("Axiodilaton constant", outward(t_lo, t_hi))
    assert Q(36492, 100000) < t_lo < t_hi < Q(36569, 100000)
    assert Q(7247, 10000) < lo/f_hi < hi/f_lo < Q(7251, 10000)
    assert Q(10738, 10000) < 2*h_lo/hi < 2*h_hi/lo < Q(10765, 10000)
    assert Q(52073, 100000) < lo < hi < Q(52092, 100000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    certify(sys.argv[1])
