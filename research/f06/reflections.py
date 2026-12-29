"""Check reflection decompositions and dimensions at charges 20 and 21."""
from itertools import product

from flat import A, HYP, ROOT, add, double_row, in_span, mul

# A reflection is either negation of one variable (coded by its index)
# or d -> i e, e -> -i d (coded by 'swap').
SWAP = "swap"


def reflect(m, s):
    if s == SWAP:
        a, b, c, d, e, f = m
        return (a, b, c, e, d, f), (d-e) % 4
    return m, 2*m[s] % 4


def coefficient(a, pair, extra):
    i, j, k = pair
    if a[i]+a[j] != 2:
        return (0, 0)
    v = ROOT[(k*a[i]+int(a[i] == 2)) % 4]
    if extra == "squares":
        return v if a[2] == 2 or a[5] == 2 else (0, 0)
    for x, y, h in extra:
        # y=None represents a single factor x.
        if y is None:
            if a[x] != 1:
                return (0, 0)
        else:
            if a[x]+a[y] != 1:
                return (0, 0)
            v = mul(v, ROOT[h*a[x] % 4])
    return v


def check(rows):
    table = {
        4294: (1, (3, 4, 0), "squares"),
        4300: (1, (3, 4, 0), "squares"),
        9777: (SWAP, (0, 1, 0), [(2, 5, 3), (3, 4, 3)]),
        9779: (SWAP, (0, 1, 1), [(2, 5, 1), (3, 4, 3)]),
        10661: (2, (0, 5, 0), [(3, None, 0), (1, 4, 0)]),
        11053: (0, (2, 5, 3), [(3, None, 0), (4, None, 0)]),
    }
    for i, (s, pair, extra) in table.items():
        assert pair in HYP
        q, v = rows[i]
        assert q == 20
        trace, plus, model = 0, {}, {}
        for a in A:
            b, h = reflect(a, s)
            assert reflect(b, s) == (a, (-h) % 4)
            if a == b:
                trace += ROOT[h][0]
            # In degree four the multiplier carries the flux coefficient
            # at a to the transformed coefficient at b.
            plus[b] = add(v.get(b, (0, 0)), mul(ROOT[h], v.get(a, (0, 0))))
            model[a] = coefficient(a, pair, extra)
        assert trace == 30
        j = next(a for a in A if model[a] != (0, 0))
        assert plus[j] != (0, 0)
        assert all(mul(model[j], plus[a]) == mul(plus[j], model[a]) for a in A), i

    basis = [b for b in product(range(3), range(2), range(2), range(3), range(3))
             if sum(b) == 4]
    assert len(basis) == 26 and sum(b[-1] % 2 == 0 for b in basis) == 16
    return table


def two_doubles(rows):
    q, v = rows[2015]
    assert q == 21 and all(a[0] < 2 for a in v)
    even = {a: c for a, c in v.items() if a[0] == 0}
    assert in_span(even, map(double_row, [(44, 48), (46, 50)]))
    assert all(0 not in HYP[i][:2] for i in (44, 48, 46, 50))
    assert sum(t[0] % 2 == 0 and sum(t) == 4 for t in product(range(3), repeat=4)) == 12
    return 60-2*12-30
