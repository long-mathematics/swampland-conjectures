"""Small-square and extremal-height checks for the threefold flux family.

Use Python 3.10 or later, from the standard library. The lattice basis is
derived from the self-duality equation. No lattice library is needed.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import lcm

from escape import row_sums, tangent, weights, witness
from hodge import reduce_rows

A = ((-1, 2), (-2, 1))
B = ((0, 1), (-1, 0))
I = ((1, 0), (0, 1))
# Symmetric directions at i are transported when we move the point.
# At rho use two independent commutators [diag(1,-1), A] and [E12, A].
dA = [((0, 4), (4, 0)), ((-2, 2), (0, 2))]
R = range(16)


def tensor(factors):
    m = [[1]]
    for g in factors:
        m = [[x*y for x in r for y in s] for r in m for s in g]
    return m


def at(slot, x, other):
    return tensor([x if j == slot else other for j in range(4)])


def act(a, v):
    return [sum(x*y for x, y in zip(r, v)) for r in a]


def inner(v, w):
    return sum((-1)**i.bit_count()*v[i]*w[15-i] for i in R)


def flatten():
    # The three 4-by-4 determinants, with row and column orders 01|23,
    # 02|13, 03|12, have alternating sum zero as polynomials.
    out = Counter()
    for j in (1, 2, 3):
        rest = [k for k in (1, 2, 3) if k != j]
        for p in permutations(range(4)):
            monomial = []
            for r, c in enumerate(p):
                bits = [r//2, 0, 0, 0]
                bits[j] = r % 2
                bits[rest[0]], bits[rest[1]] = divmod(c, 2)
                monomial.append(sum(x << i for i, x in enumerate(reversed(bits))))
            inversions = sum(p[i] > p[k] for i, k in combinations(range(4), 2))
            out[tuple(sorted(monomial))] += (-1)**(j-1+inversions)
    assert not any(out.values())
    print('determinant identity, 72 signed terms')


def kernel():
    c = tensor([A]*4)
    mat = [[x-9*(i == j) for j, x in enumerate(row)] for i, row in enumerate(c)]
    a, pivots = reduce_rows(mat, 16)
    assert len(pivots) == 8
    basis = []
    for j in R:
        if j in pivots:
            continue
        v = [F(i == j) for i in R]
        for i, pivot in enumerate(pivots):
            v[pivot] = -a[i][j]
        assert not any(act(mat, v))
        basis.append(v)
    g = [[inner(v, w) for w in basis] for v in basis]
    a, cols = reduce_rows([r+[F(i == j) for j in range(8)] for i, r in enumerate(g)], 8)
    assert len(cols) == 8 and all(row[i+8] == F(8, 9) for i, row in enumerate(a))
    d = lcm(*(x.denominator for v in basis for x in v))
    print('kernel rank', len(pivots), 'denominator', d, 'dual diagonal 8/9')
    return [[int(d*x) for x in v] for v in basis], d


def orbits(labels):
    # Unit of order six fixing (1+i sqrt(3))/2.
    unit = ((1, -1), (1, 0))
    ops = [at(i, unit, I) for i in range(4)]
    pending = set(labels)
    sizes = Counter()
    while pending:
        v = min(pending)
        orb = {v}
        todo = [v]
        while todo:
            u = todo.pop()
            for op in ops:
                w = tuple(act(op, u))
                assert labels[w] == labels[v]
                if w not in orb:
                    orb.add(w)
                    todo.append(w)
        assert orb <= pending
        pending -= orb
        sizes[labels[v], len(orb)] += 1
    assert sizes == {(True, 6): 3, (True, 54): 1, (False, 6): 1, (False, 54): 3}
    print('Hodge, orbit size:', sizes)


def small():
    m, d = kernel()
    # Each free coefficient is an original word entry, hence integral.
    # Cauchy-Schwarz gives |x|^2 <= 6*(8/9) < 9, so test [-2,2]^8.
    # Use two lists of four-coordinate combinations for the quadratic test.
    def half(rows):
        for c in product(range(-2, 3), repeat=4):
            v = [sum(x*y for x, y in zip(c, col)) for col in zip(*rows)]
            yield v, inner(v, v)
    left, right = list(half(m[:4])), list(half(m[4:]))
    dh = [at(i, A, I) for i in range(4)]
    dc = [at(i, x, A) for i in range(4) for x in dA]
    counts = Counter()
    labels = {}
    for v, qv in left:
        for w, qw in right:
            q = qv+qw+2*inner(v, w)
            if not 0 < q <= 6*d*d:
                continue
            z = [x+y for x, y in zip(v, w)]
            if any(x % d for x in z):
                continue
            label = [x//d for x in z]
            assert inner(label, label)*d*d == q
            hodge = not any(map(sum, zip(*(act(c, label) for c in dh))))
            rank = len(reduce_rows([act(c, label) for c in dc], 16)[1])
            counts[inner(label, label), hodge, rank] += 1
            if inner(label, label) == 6:
                labels[tuple(label)] = hodge
    assert counts == {(4, True, 4): 54, (4, False, 4): 54,
                      (6, True, 8): 72, (6, False, 8): 168}
    orbits(labels)
    print('square, Hodge, real differential rank:', sorted(counts.items()))


def height():
    groups = tuple(range(4))
    full = {w: opts for w, opts in weights(groups).items() if all(w)}
    options = [w for w in full if w[0] == 1]
    bases = [s for a in combinations(options, 4) if (s := list(row_sums(a)))]
    assert len(bases) == 58 and list(map(max, zip(*bases))) == [2]*4
    cost, gram = witness(groups, full, ((4, 2, 2, 2),
        [(1, -1, -1, -1), (1, -1, -1, 1), (1, -1, 1, -1), (1, 1, -1, -1)]))
    assert (cost, gram) == (60, 21743271936)
    v = [[3, 0, 1, 0, 3][i.bit_count()] for i in R]
    assert inner(v, v) == 24
    assert not any(map(sum, zip(*(act(at(i, B, I), v) for i in range(4)))))
    h = {(groups, u): c for u, c in zip(product((1, -1), repeat=4), v)}
    assert tangent(groups, h) == 1358954496
    print('58 bases, maximal exponent 2, witness cost 60T, Hodge cost 24T')


if __name__ == '__main__':
    flatten()
    small()
    height()
