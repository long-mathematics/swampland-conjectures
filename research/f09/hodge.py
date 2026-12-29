"""Second check of the Hodge exponents for all four-factor groupings.

Enumerate vertices of the possible height regions. Compute kernels of the
circle generator on the allowed words and use necessary rank tests above
the claimed exponents. At the claimed endpoints, verify full-rank examples
with integer arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm
from random import Random

from escape import CASES, determinant, weights, tangent


def vertices(rows, k):
    # Maxima on closed bounded polytopes are reached at vertices.
    constraints = [(w, (-1, 1)) for w in rows if w > (0,)*k]
    for i in range(k):
        constraints.append((tuple(int(i == j) for j in range(k)), (0,)))
    points = set()
    for selected in combinations(constraints, k):
        a, ends = zip(*selected)
        d = determinant(a)
        if not d:
            continue
        adj = [[(-1)**(i+j)*determinant([r[:j]+r[j+1:] for h, r in enumerate(a)
                                        if h != i]) for i in range(k)] for j in range(k)]
        for end in product(*ends):
            b = [sum(x*y for x, y in zip(row, end)) for row in adj]
            if min(x*d for x in b) >= 0:
                points.add(tuple(F(x, d) for x in b))
    return points


def reduce_rows(matrix, n):
    a = [list(map(F, r)) for r in matrix]
    pivots = []
    for j in range(n):
        i = len(pivots)
        s = next((h for h in range(i, len(a)) if a[h][j]), None)
        if s is None:
            continue
        a[i], a[s] = a[s], a[i]
        a[i] = [x / a[i][j] for x in a[i]]
        for u, row in enumerate(a):
            if i != u and row[j]:
                a[u] = [x-row[j]*y for x, y in zip(row, a[i])]
        pivots.append(j)
    return a, pivots


def circle_basis(slots, allowed):
    words = list(product((1, -1), repeat=len(slots)))
    inputs = [u for u in words if u in allowed]
    mat = [[0]*len(inputs) for _ in words]
    for j, u in enumerate(inputs):
        for i, x in enumerate(u):
            v = u[:i]+(-x,)+u[i+1:]
            mat[words.index(v)][j] -= x
    a, pivots = reduce_rows(mat, len(inputs))
    for free in range(len(inputs)):
        if free in pivots:
            continue
        y = [F(0)]*len(inputs)
        y[free] = F(1)
        for i, j in enumerate(pivots):
            y[j] = -a[i][free]
        assert all(sum(c*x for x, c in zip(y, r)) == 0 for r in mat)
        d = lcm(*(x.denominator for x in y))
        yield {(slots, u): int(x*d) for u, x in zip(inputs, y) if x}


def sector_spaces(groups, supported, p):
    for r in (2, 4):
        if r > 2*p:
            continue
        for slots in combinations(range(4), r):
            allowed = {}
            for u in product((1, -1), repeat=r):
                w = tuple(sum(x for i, x in zip(slots, u) if groups[i] == j)
                          for j in range(1 + max(groups)))
                if not any(w) or w in supported:
                    allowed[u] = w
            basis = list(circle_basis(slots, allowed))
            if basis:
                yield slots, basis, {allowed[u] for h in basis for _, u in h}


def classify(groups, supported, p, seed):
    k = max(groups)+1
    spaces = list(sector_spaces(groups, supported, p))
    all_rows = set().union(*(ws for _, _, ws in spaces))
    if len(reduce_rows(all_rows, k)[1]) < k:
        return 'diagonal kernel'
    # A single two-slot sector imposes at most one complex equation.
    # Merge proportional copies of the same equation on the same groups.
    fixed_rows = set()
    count = 0
    for slots, basis, ws in spaces:
        if len(slots) == 4:
            count += 4
        elif len(basis) > 1:
            count += 1
        else:
            fixed_rows.update(w for w in ws if w > (0,)*k)
    if count + len(fixed_rows) < k:
        return 'sector count'
    # The only other cases sent here should reach a claimed coordinate maximum.
    # The seeded choices supply positive certificates only.
    for _ in range(12):
        h = {}
        for _, basis, _ in spaces:
            for gen in basis:
                c = seed.randrange(1, 31)
                for u, x in gen.items():
                    h[u] = h.get(u, 0)+c*x
        if tangent(groups, h):
            return 'witness'
    raise AssertionError((groups, supported, p))


def check(ms, p, expected):
    from collections import Counter
    k = len(ms)
    groups = [j for j, m in enumerate(ms) for _ in range(m)]
    rows = [w for w, opts in weights(groups).items()
            if any(len(s) <= 2*p for s, _ in opts)]
    pts = vertices(rows, k)
    seed = Random(831)
    results = {}
    attained = set()
    for b in sorted(pts):
        if all(2*x < m for x, m in zip(b, expected)):
            continue
        den = lcm(*(x.denominator for x in b))
        y = [int(x*den) for x in b]
        support = frozenset(w for w in rows
                            if abs(sum(x*z for x, z in zip(y, w))) <= den)
        if support not in results:
            results[support] = classify(groups, support, p, seed)
        if results[support] == 'witness':
            assert all(2*x <= m for x, m in zip(b, expected)), (b, ms, p)
            attained.update(i for i, (x, m) in enumerate(zip(b, expected)) if 2*x == m)
    assert len(attained) == k
    print(ms, p, len(pts), 'vertices, twice exponents', expected, dict(Counter(results.values())))


if __name__ == '__main__':
    for (ms, _, _), twice in zip(CASES, [(1,), (2, 3), (3, 3), (4, 5, 5), (5,)*4]):
        check(ms, 1, (3, 5, 5) if ms == (2, 1, 1) else twice)
        check(ms, 2, twice)
