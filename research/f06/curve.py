"""All-orders certificate for the orbit with Q=23 and Hessian rank 82."""
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys

from critical import A, add, comp, conj, one, origin, scale, times, zero

# P = sqrt(2) ab + c^2 - d^2 + i(e^2+f^2)
P = [((1, 1, 0, 0, 0, 0), (0, 1, 0, -1)),
     ((0, 0, 2, 0, 0, 0), one),
     ((0, 0, 0, 2, 0, 0), scale(-1, one)),
     ((0, 0, 0, 0, 2, 0), (0, 0, 1, 0)),
     ((0, 0, 0, 0, 0, 2), (0, 0, 1, 0))]
STD = [a for a in product(range(3), repeat=6) if sum(a) % 2 == 0]
INDEX = frozenset(STD)
DIM = 10
BOUND = DIM**2 + 2*DIM - 1


@cache
def rule(m):
    if m in INDEX:
        return [(4, add(m, a), c) for a, c in P]
    i = m.index(max(m))
    b = tuple(x-4*(j == i) for j, x in enumerate(m))
    return [(a[i], add(b, a), c) for a, c in P if a[i]]


def moment_series(initial):
    # 4^(n+2) L(x^m P^n). Nonstandard moments use integration by parts.
    @cache
    def moment(m, n):
        w = zero
        if m in INDEX:
            if not n:
                return scale(16, initial.get(m, zero))
            factor = 1
        else:
            i = m.index(max(m))
            if m[i] > 3:
                b = tuple(x-4*(j == i) for j, x in enumerate(m))
                u = scale(m[i]-3, moment(b, n))
                assert all(v % 4 == 0 for v in u)
                w = tuple(v//4 for v in u)
            factor = n
        if n:
            for k, a, c in rule(m):
                t = moment(a, n-1)
                if t != zero:
                    w = add(w, scale(factor*k, times(c, t)))
        return w

    for n in range(BOUND+2):
        yield {m: c for m in STD if (c := moment(m, n)) != zero}
    moment.cache_clear()


def include(basis, v):
    # Exact fraction-free elimination over Q(zeta_8).
    while v:
        i = min(v)
        if i not in basis:
            d = gcd(*(n for c in v.values() for n in c))
            basis[i] = {a: tuple(n//d for n in c) for a, c in v.items()}
            return
        u = basis[i]
        t, w = v[i], scale(-1, u[i])
        r = {}
        for a in u.keys() | v.keys():
            c = add(times(t, u.get(a, zero)), times(w, v.get(a, zero)))
            if c != zero:
                r[a] = c
        assert i not in r
        v = r


def verify_curve(amps):
    g = {comp(a): c for a, c in amps.items()}
    h = {a: conj(c) for a, c in amps.items()}
    assert h[A[0]] == one
    basis = {}
    for initial in (g, h):
        for n, v in enumerate(moment_series(initial)):
            assert origin not in v
            c = v.get(A[0], zero)
            assert all(v.get(a, zero) == times(c, h.get(a, zero)) for a in A)
            if n == 2 and initial is g:
                assert c == scale(512, one)
            include(basis, v)
            assert len(basis) <= DIM
    assert len(basis) == DIM
    print("Rank-82 curve, dimension of moment span", len(basis),
          "through order", BOUND+1)


if __name__ == "__main__":
    from critical import parse
    rows = Path(sys.argv[1]).read_text().splitlines()
    r, q, _, amps = parse(rows[2100])
    assert (r, q) == (82, 23)
    verify_curve(amps)
