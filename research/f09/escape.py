"""Exhaustive upper bounds and full-rank witnesses for the cusp exponents.

Run with plain Python 3. No floating point operations or library dependencies.
"""
from fractions import Fraction as F
from itertools import combinations, product


def determinant(a):
    if not a:
        return 1
    return sum((-1)**i * x * determinant([r[:i]+r[i+1:] for r in a[1:]])
               for i, x in enumerate(a[0]) if x)


def row_sums(a):
    """Row 1-norms of the inverse, by cofactors."""
    d = abs(determinant(a))
    if d:
        for j in range(len(a)):
            yield F(sum(abs(determinant([r[:j]+r[j+1:] for h, r in enumerate(a)
                                         if h != i])) for i in range(len(a))), d)


def weights(groups):
    """Represent each nonzero weight, including both signs, by all of its tensor words."""
    k = 1 + max(groups)
    out = {}
    for width in (2, 4):
        for slots in combinations(range(4), width):
            for letters in product((1, -1), repeat=width):
                w = tuple(sum(x for i, x in zip(slots, letters) if groups[i] == j)
                          for j in range(k))
                if any(w):
                    out.setdefault(w, []).append((slots, letters))
    return out


def tangent(groups, h):
    """Gram determinant of the infinitesimal map on all symmetric directions."""
    cols = []
    for j in range(1 + max(groups)):
        for flip in (False, True):
            col = {}
            for (slots, letters), c in h.items():
                for r, slot in enumerate(slots):
                    if groups[slot] != j:
                        continue
                    x = letters[r]
                    target = letters[:r]+(-x,)+letters[r+1:] if flip else letters
                    key = slots, target
                    col[key] = col.get(key, 0) + c * (1 if flip else x)
            cols.append(col)
    return determinant([[sum(x * b.get(key, 0) for key, x in a.items())
                         for a in cols] for b in cols])


def opposite(w):
    return tuple(-x for x in w)


def witness(groups, words, proof):
    # Heights are t**(b_i/2). The normalized tensor is sqrt(t) times h.
    b, rows = proof
    k = len(b)
    assert len(rows) == k
    h = {}
    cost = 0
    for i, row in enumerate(rows):
        assert abs(sum(x*y for x, y in zip(row, b))) == 2
        slots, letters = min(words[row], key=lambda pair: any(pair[0] == I for I, _ in h))
        assert (slots, letters) not in h and (slots, opposite(letters)) not in h
        c = i+1
        h[slots, letters] = c
        h[slots, opposite(letters)] = c*(-1)**letters.count(-1)
        cost += (4 if len(slots) == 2 else 2) * c*c
    d = tangent(groups, h)
    assert d > 0, proof
    return cost, d


# One example per inequivalent position. Double every exponent for integers.
CASES = [
    ((4,), 2, [
        ((1,), [(2,)])]),
    ((3, 1), 10, [
        ((2, 0), [(1, 1), (1, -1)]),
        ((1, 5), [(-2, 0), (-3, 1)])]),
    ((2, 2), 13, [
        ((3, 1), [(1, -1), (0, -2)])]),
    ((2, 1, 1), 139, [
        ((4, 2, 0), [(1, -1, 0), (0, -1, 1), (0, -1, -1)]),
        ((4, 8, 2), [(-1, 0, 1), (-2, 1, 1), (-2, 1, -1)])]),
    ((1, 1, 1, 1), 3361, [
        ((10, 4, 2, 6), [(0, -1, 1, 0), (0, -1, 0, 1),
                          (1, -1, 1, -1), (1, -1, -1, -1)])])
]


def check(ms, count, examples):
    k = len(ms)
    groups = [j for j, m in enumerate(ms) for _ in range(m)]
    words = weights(groups)
    possible = [w for w in words if w > (0,)*k]
    bases = [vals for a in combinations(possible, k) if (vals := list(row_sums(a)))]
    assert len(bases) == count
    best = list(map(max, zip(*bases)))
    for j, m in enumerate(ms):
        rep = ms.index(m)
        assert examples[rep][0][rep] == 2*best[j]
    print(ms, count, 'exponents', *map(str, best))
    for proof in examples:
        c, d = witness(groups, words, proof)
        print('  twice powers', proof[0], 'cost/t', c, 'Gram determinant', d)


if __name__ == '__main__':
    for case in CASES:
        check(*case)
