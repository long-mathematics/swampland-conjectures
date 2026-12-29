"""Check every square-curve coefficient by the multinomial formula."""
from functools import cache
from itertools import product
from math import comb, prod
from pathlib import Path
import sys

from critical import add, comp, conj, one, parse, scale, times, zero

N = 120
BINOM = [[comb(n, i) for i in range(n+1)] for n in range(N+1)]


@cache
def block(coefficient, steps, start, residue):
    # Exponential generating function of one factor of 4P.
    power = one
    out = []
    for k in range(N+1):
        m = tuple(a+k*b for a, b in zip(start, steps))
        if tuple(x % 4 for x in m) == residue:
            up = prod(prod(range(t+1, x, 4)) for t, x in zip(residue, m))
            down = 4**sum(x//4 for x in m)
            assert all(u % down == 0 for u in power)
            out.append((k, tuple(u//down*up for u in power)))
        power = scale(4, times(coefficient, power))
    return tuple(out)


@cache
def combine(left, right):
    v = [zero]*(N+1)
    for i, a in left:
        for j, b in right:
            if i+j > N:
                break
            v[i+j] = add(v[i+j], scale(BINOM[i+j][j], times(a, b)))
    return tuple((i, a) for i, a in enumerate(v) if a != zero)


def expand(m, weights):
    ii, root = (0, 0, 1, 0), (0, 1, 0, -1)
    w = [zero]*(N+1)
    for r, c in weights.items():
        a = block(root, (1, 1), m[:2], r[:2])
        b, d, e, f = [block(u, (2,), (x,), (y,))
                      for u, x, y in zip([one, scale(-1, one), ii, ii], m[2:], r[2:])]
        if a and b and d and e and f:
            coeff = combine(a, combine(combine(b, d), combine(e, f)))
            for k, v in coeff:
                w[k] = add(w[k], scale(16, times(c, v)))
    return w


def main(path):
    from curve import moment_series
    r, q, _, amps = parse(path.read_text().splitlines()[2100])
    assert (r, q) == (82, 23)
    for weights in ({comp(a): c for a, c in amps.items()},
                    {a: conj(c) for a, c in amps.items()}):
        target = list(moment_series(weights))
        assert len(target) == N+1
        for m in product(range(3), repeat=6):
            if sum(m) % 2 == 0:
                assert expand(m, weights) == [v.get(m, zero) for v in target]
    print("All 2 x 365 x 121 moments agree with direct expansion")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
