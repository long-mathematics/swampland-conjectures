"""Division-free determinant by sparse Laplace expansion, without modular ranks."""
from fractions import Fraction
from functools import cache

from witness import A, D, FLUX, MARGINAL, ROOT


def times(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c+b*d)


def entry(l, c):
    # Gamma factor after extracting sqrt(pi) q^(3-j), q = Gamma(1/3)/sqrt(pi).
    # Remaining scalar is 2^(b/3) 3^(e/2) times an Eisenstein integer.
    b = e = 0
    for j, a in zip(l, A):
        t = a*j
        x, y = ROOT[t]
        c = times(c, (1-x, -y))
        b += (0, -1, 0, 0, 3, 4)[t]
        e += (0, 1, 0, 0, -1, -1)[t]
    return b, e, c


def entries():
    index = {tuple(x-1 for x in l): i for i, l in enumerate(MARGINAL)}
    h = {}
    for l, (x, y) in FLUX.items():
        i = index[tuple(j-1 for j in l)]
        h[i, 83] = h[83, i] = entry(l, (x+y, -y))
        L = tuple(d-j for d, j in zip(D, l))
        v = entry(L, (x, y))
        for k, u in index.items():
            target = tuple(t-j-1 for t, j in zip(L, k))
            if target in index:
                assert (u, index[target]) not in h
                h[u, index[target]] = v
    assert all(h[j, i] == v for (i, j), v in h.items())
    return h


def add(z, key, x, y):
    r, s = z.get(key, (0, 0))
    if x+r or y+s:
        z[key] = x+r, y+s
    else:
        z.pop(key, None)


def expansion(h):
    n = 84
    neighbors = [sum(1 << j for j in range(n) if (i, j) in h) for i in range(n)]

    def bits(x):
        while x:
            t = x & -x
            yield t
            x -= t

    @cache
    def minor(r, c):
        if not r:
            return 1, {(0, 0): (1, 0)}
        # Choose a shortest row or column. A bit denotes an original index.
        _, swap, b, targets = min(
            ((neighbors[t.bit_length()-1] & y).bit_count(), rev, t,
             neighbors[t.bit_length()-1] & y)
            for x, y, rev in [(r, c, False), (c, r, True)] for t in bits(x))
        result, count = {}, 0
        for v in bits(targets):
            i, j = (v, b) if swap else (b, v)
            k, det = minor(r-i, c-j)
            count += k
            a, e, z = h[i.bit_length()-1, j.bit_length()-1]
            sign = (-1)**((r & (i-1)).bit_count()+(c & (j-1)).bit_count())
            for (f, g), w in det.items():
                u, v2 = times(z, w)
                add(result, (a+f, e+g), sign*u, sign*v2)
        return count, result

    size = (1 << n)-1
    count, raw = minor(size, size)
    result = {}
    for (a, e), (u, v) in raw.items():
        scale = Fraction(2)**(a//3) * Fraction(3)**(e//2)
        add(result, (a % 3, e % 2), scale*u, scale*v)
    return count, result


def check():
    h = entries()
    count, det = expansion(h)
    assert count == 210096
    unit = 2**477 * 3**201
    assert det == {(0, 0): (-407*unit, 6125*unit)}
    print(len(h), "entries,", count, "nonzero products in the determinant")
    print("det = 2^477 3^201 (6125 omega - 407)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
