"""Exact F06 check in Becker et al., arXiv:2407.16758v2, tau=i.

Run with python3 verify_tadpole.py (standard library, Python >=3.10).
Gaussian integers are pairs. No Gamma values or numerical ranks are used.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, isqrt, prod

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

LABELS = [x for x in product(range(1, 4), repeat=6) if sum(x) == 10]
INDEX = {x: j for j, x in enumerate(LABELS)}
TAU = len(LABELS)
assert TAU == 90
ROOT = ((1, 0), (0, 1), (-1, 0), (0, -1))
ZERO = (0, 0)


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def norm(x):
    return x[0]**2 + x[1]**2


def dots(a, b):
    return sum(x*y for x, y in zip(a, b))


def period_factor(label):
    z = (1, 0)
    for j in label:
        a, b = ROOT[j]
        z = mul(z, (1-a, -b))
    return z


def label(i):
    return ''.join(map(str, LABELS[i]))


def check_cycles():
    # (B.8)-(B.11), truncated on the first 182 ternary indices.
    basis = list(product(range(3), repeat=6))[:182]
    assert basis[-1] == (0, 2, 0, 2, 0, 1)
    def intersection(n, m):
        return sum((-1)**j * prod(int(x == (y+j) % 4) - int((x+1) % 4 == (y+j) % 4)
                                   for x, y in zip(n, m)) for j in range(4))
    mat = [[intersection(n, m) for m in basis] for n in basis]
    # Obtain a candidate inverse quickly, then certify the result over Z.
    size = len(mat)
    p = 1000003
    a = [r+[int(i == j) for j in range(size)] for i, r in enumerate(mat)]
    for j in range(size):
        k = next(i for i in range(j, size) if a[i][j])
        a[j], a[k] = a[k], a[j]
        inv = pow(a[j][j], -1, p)
        a[j] = [x*inv % p for x in a[j]]
        for i, row in enumerate(a):
            if i != j and row[j]:
                a[i] = [(x-row[j]*y) % p for x, y in zip(row, a[j])]
    inverse = [[(x+p//2) % p-p//2 for x in r[size:]] for r in a]
    for i, row in enumerate(mat):
        for j, col in enumerate(zip(*inverse)):
            assert dots(row, col) == (i == j)
            assert row[j] == -mat[j][i]
    assert sum(sum(l) % 4 == 2 for l in product(range(1, 4), repeat=6)) == size
    print("Intersection lattice: 182 cycles, skew, integral inverse verified")
    return basis, inverse


def check_witness(basis, inverse, coefficients, charge):
    # Input is 64 A, in the paper's chi basis.
    terms = [(tuple(map(int, k)), a) for k, a in coefficients.items()]
    assert all(l in INDEX for l, _ in terms)
    amplitudes = [mul(a, period_factor(l)) for l, a in terms]
    N, M = [], []
    for n in basis:
        parts = [mul(b, ROOT[dots(l, n) % 4]) for (l, _), b in zip(terms, amplitudes)]
        x, y = map(sum, zip(*parts))
        assert x % 64 == y % 64 == 0
        N.append(x//64)
        M.append(-y//64)
    assert -dots(N, [dots(row, M) for row in inverse]) == charge
    assert sum(2**(l.count(2)//2)*norm(a) for l, a in terms) == charge
    print("Integral periods and both charges verified:", list(coefficients), charge)


def orbits():
    # Lex-minimal sets have lex-minimal prefixes. Verify coverage by orbit counts.
    actions = [tuple(INDEX[tuple(l[t] for t in perm)] for l in LABELS)
               for perm in permutations(range(6))]
    # Independent count by Burnside. An invariant support is a union of cycles.
    fixed = [0]*5
    for p in actions:
        todo = set(range(90))
        ways = [1, 0, 0, 0, 0]
        while todo:
            i = min(todo)
            length = 0
            while i in todo:
                todo.remove(i)
                length += 1
                i = p[i]
            for k in range(4, length-1, -1):
                ways[k] += ways[k-length]
        fixed = [x+y for x, y in zip(fixed, ways)]
    reps = [()]
    for size in range(1, 5):
        new = []
        covered = 0
        for prefix in reps:
            start = prefix[-1]+1 if prefix else 0
            for i in range(start, len(LABELS)):
                s = prefix+(i,)
                for p in actions:
                    if tuple(sorted(p[j] for j in s)) < s:
                        break
                else:
                    new.append(s)
                    covered += len({tuple(sorted(p[j] for j in s)) for p in actions})
        assert covered == comb(90, size)
        assert fixed[size] == len(actions)*len(new)
        reps = new
        yield size, reps


def phases(s):
    # Remove the common fourth root of unity from the periods.
    g = {(0,)*len(s)}
    for d in range(6):
        a = tuple((LABELS[x][d]-LABELS[s[0]][d]) % 4 for x in s)
        g.update({tuple((b+c*j) % 4 for b, c in zip(t, a))
                  for j in (1, 2, 3) for t in g})
    return tuple(sorted(g))


@cache
def residues(g):
    # The real and imaginary period congruences, two columns per label.
    # For g of order m, character orthogonality implies m*b is Gaussian integral.
    m = len(g)
    d = 2*len(g[0])
    rows = []
    for h in g:
        for offset in (0, 1):
            rows.append([v for k in h for v in ROOT[(offset-k) % 4]])
    # Unimodular Euclidean row operations give a triangular system.
    for j in range(d):
        for i in range(j+1, len(rows)):
            while rows[i][j]:
                q = rows[j][j]//rows[i][j]
                rows[j], rows[i] = rows[i], [x-q*y for x, y in zip(rows[j], rows[i])]
        assert rows[j][j]
    assert all(not any(r) for r in rows[d:])
    solutions = [()]
    for j in reversed(range(d)):
        nxt = []
        for v in solutions:
            t = dots(v, rows[j][j+1:])
            for a in range(m):
                if (a*rows[j][j]+t) % m == 0:
                    nxt.append((a,)+v)
        solutions = nxt
    assert len(solutions) == abs(prod(rows[j][j] for j in range(d)))
    result = [tuple(zip(v[::2], v[1::2])) for v in solutions]
    # Check every residue on the original, unreduced phase conditions.
    for u in result:
        for h in g:
            parts = [mul(z, ROOT[k]) for k, z in zip(h, u)]
            assert all(sum(row) % m == 0 for row in zip(*parts))
    return result


def weight(i):
    return 2**(6-LABELS[i].count(2)//2)


@cache
def minimum_charge(g, weights):
    m = len(g)
    def least(z):
        return sum(min(x, m-x)**2 for x in z) or m*m  # support is exact
    return min(Fraction(sum(w*least(z) for w, z in zip(weights, v)), m*m)
               for v in residues(g))


def lifts(g, weights, cap):
    """Enumerate all nonzero-coordinate lifts up to the charge cap."""
    m = len(g)
    for v in residues(g):
        choices = []
        for (a, b), w in zip(v, weights):
            # Round each coordinate bound, never the squared disk radius.
            radius_sq = cap*m*m//w
            B = isqrt(radius_sq)
            xs = range(-B+(a+B) % m, B+1, m)
            ys = range(-B+(b+B) % m, B+1, m)
            choices.append([(x, y) for x in xs for y in ys if 0 < x*x+y*y <= radius_sq])
        for u in product(*choices):
            q = Fraction(sum(w*norm(z) for w, z in zip(weights, u)), m*m)
            if q <= cap:
                for h in g:
                    parts = [mul(z, ROOT[k]) for k, z in zip(h, u)]
                    assert all(sum(row) % m == 0 for row in zip(*parts))
                yield q, u


@cache
def edges(i):
    # (3.25). For a surviving Hessian entry the three labels sum to (5,...,5).
    z = LABELS[i]
    es = []
    for j, l in enumerate(LABELS):
        k = tuple(5-a-b for a, b in zip(l, z))
        if k in INDEX:
            es.append((j, INDEX[k]))
    return es+[(TAU, i), (i, TAU)]


def graph(s):
    a = {i: {} for i in range(TAU+1)}
    for k in s:
        for i, j in edges(k):
            assert j not in a[i]
            a[i][j] = k
    return a


def structural_bound(a):
    # Matching plus a certified vertex cover in the row-column graph.
    match = {}
    def augment(i):
        for j in a[i]:
            if j in used:
                continue
            used.add(j)
            if j not in match or augment(match[j]):
                match[j] = i
                return True
        return False
    for i in a:
        used = set()
        augment(i)
    left = set(a)-set(match.values())
    while True:
        right = {j for i in left for j in a[i]}
        more = {match[j] for j in right if j in match}-left
        if not more:
            break
        left.update(more)
    assert len(a)-len(left)+len(right) == len(match)
    return len(match)


def peel(a):
    # A row with one off-diagonal neighbor gives an invertible 2x2 pivot.
    removed = 0
    while True:
        i = next((i for i in sorted(a) if len(a[i]) == 1 and i not in a[i]), None)
        if i is None:
            break
        j = next(iter(a[i]))
        for k in (i, j):
            for h in list(a[k]):
                del a[h][k]
            del a[k]
        removed += 2
    return removed, {i: r for i, r in a.items() if r}


def blocks(a):
    # Each edge's omitted constant is indexed by (mixed?, number of twos).
    # Verify that its exponent vector is the sum of the endpoint vectors.
    # This allows removal by invertible diagonal congruence.
    types = list(product((False, True), (0, 2, 4)))
    todo = set(a)
    while todo:
        start = min(todo)
        signs = {start: 0}
        potentials = {start: (0,)*len(types)}
        stack = [start]
        while stack:
            i = stack.pop()
            for j, k in a[i].items():
                t = (TAU in (i, j), LABELS[k].count(2))
                v = tuple(int(c == t)-x for c, x in zip(types, potentials[i]))
                if j not in potentials:
                    potentials[j] = v
                    signs[j] = 1-signs[i]
                    stack.append(j)
                assert potentials[j] == v and signs[j] != signs[i]
        todo.difference_update(signs)
        yield tuple(sorted(i for i in signs if not signs[i])), tuple(sorted(i for i in signs if signs[i]))


def gaussian_rank(matrix):
    a = [list(row) for row in matrix]
    rank = 0
    for j in range(len(a[0])):
        i = next((i for i in range(rank, len(a)) if a[i][j] != ZERO), None)
        if i is None:
            continue
        a[i], a[rank] = a[rank], a[i]
        for r in range(rank+1, len(a)):
            x, y = a[rank][j], a[r][j]
            for k in range(j, len(a[0])):
                f, g = mul(x, a[r][k]), mul(y, a[rank][k])
                a[r][k] = (f[0]-g[0], f[1]-g[1])
        rank += 1
    return rank


def exact_rank(a, components, b):
    def entry(i, j):
        if j not in a[i]:
            return ZERO
        x, y = b[a[i][j]]
        return (x, -y) if TAU in (i, j) else (x, y)
    return 2*sum(gaussian_rank([[entry(i, j) for j in cols] for i in rows])
                 for rows, cols in components)


def run():
    for l in LABELS:
        assert norm(period_factor(l))*weight(INDEX[l]) == 2**(12+l.count(2)//2)
    basis, inverse = check_cycles()
    single = {'112222': (2, 0)}
    witness = {'111223': (1, 1), '113221': (1, 1), '221131': (2, 0), '222112': (0, 1)}
    check_witness(basis, inverse, single, 16)
    check_witness(basis, inverse, witness, 20)
    assert peel(graph([INDEX[tuple(map(int, '112222'))]])) == (36, {})
    target = Fraction(17, 5)
    winners = []
    for size, reps in orbits():
        feasible = 0
        for s in reps:
            g = phases(s)
            weights = tuple(map(weight, s))
            q0 = minimum_charge(g, weights)
            if q0 > 40:
                continue
            feasible += 1
            a = graph(s)
            upper = structural_bound(a)
            if upper < target*q0:
                continue
            removed, core = peel(a)
            components = list(blocks(core))
            summary = Counter()
            for q, values in lifts(g, weights, 5*upper//17):
                rank = removed+exact_rank(core, components, dict(zip(s, values)))
                assert rank <= upper and rank <= target*q
                summary[int(q) if q.denominator == 1 else q, rank] += 1
                if rank == target*q:
                    winners.append((s, values, len(g)))
            print(' '.join(map(label, s)), 'term rank', upper, 'peeled', removed,
                  'residual block sizes', [len(r)+len(c) for r, c in components],
                  'counts (Q,rank)', dict(summary))
        assert feasible == [2, 21, 56, 571][size-1]
        print(size, 'labels:', len(reps), 'support orbits,', feasible, 'admit charge <=40')
    assert len(winners) == 64 and len({s for s, _, _ in winners}) == 1
    s, _, m = winners[0]
    assert list(map(label, s)) == list(witness)
    # Recover the complete family from Eq. (4.8), including all unit phases.
    family = set()
    for phase, relative, sign, branch in product(ROOT, ROOT, (1, -1), (1, -1)):
        v = [(1, 1), (branch, branch), mul(relative, (2, 0)),
             mul(relative, (0, sign) if branch == 1 else (sign, 0))]
        nums = [mul(mul(phase, z), period_factor(LABELS[i])) for i, z in zip(s, v)]
        assert all(t*m % 64 == 0 for z in nums for t in z)
        family.add(tuple((x*m//64, y*m//64) for x, y in nums))
    assert family == {v for _, v, _ in winners}
    print('Maximum for supports of sizes 1 through 4: 17/5, one support orbit, 64 vectors on its representative.')


if __name__ == '__main__':
    run()
