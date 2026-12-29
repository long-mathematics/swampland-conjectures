"""Check analytic non-isolation certificates against run.py's ranks.txt."""
from collections import Counter
from functools import cache
import hashlib
from itertools import combinations, product
from math import gcd
from pathlib import Path
import sys

from critical import A, comp, flat_line, times, z
from run import HERE, record

# A pair id specifies the hyperplane x_i = z^(-1-2k) x_j.
HYP = [(i, j, k) for i, j in combinations(range(6), 2) for k in range(4)]
ROOT = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


@cache
def columns(key):
    i, j, k = HYP[key]
    # Rows of the spanning set on all degree-two monomials of the
    # remaining four variables. Coefficients are in u coordinates.
    rows = []
    for a in A:
        if a[i] or a[j] != 2:
            continue
        v = {}
        for m in range(3):
            b = list(a)
            b[i], b[j] = m, 2-m
            v[tuple(b)] = ROOT[(k*m+int(m == 2)) % 4]
        rows.append(v)
    assert len(rows) == 10
    return rows


def reduce_row(v, basis):
    while v:
        j = min(v)
        if j not in basis:
            break
        row = basis[j]
        a, b = v[j]
        w = {k: mul(c, row[j]) for k, c in v.items()}
        for k, x in row.items():
            y = add(w.get(k, (0, 0)), mul(x, (-a, -b)))
            if y == (0, 0):
                w.pop(k, None)
            else:
                w[k] = y
        v = w
    return v


def in_span(v, rows):
    basis = {}
    for row in rows:
        w = reduce_row(row, basis)
        if w:
            j = min(w)
            x, y = w[j]
            w = {i: mul(t, (x, -y)) for i, t in w.items()}
            g = gcd(*(u for t in w.values() for u in t))
            basis[j] = {i: (x//g, y//g) for i, (x, y) in w.items()}
    return not reduce_row(v, basis)


@cache
def survives(keys):
    # Nonzero after quotient by all x_i^3, tested at z=192 mod 1009.
    p = 1009
    assert pow(192, 4, p) == p-1
    f = {(0,)*6: 1}
    for key in keys:
        i, j, k = HYP[key]
        g = {}
        for x, c in f.items():
            for a, w in [(i, 1), (j, -pow(192, -1-2*k, p))]:
                if x[a] == 2:
                    continue
                y = x[:a]+(x[a]+1,)+x[a+1:]
                g[y] = (g.get(y, 0)+c*w) % p
        f = g
    return any(f.values())


@cache
def bad_axis(b):
    # All residues of n*b. For a valid axis, no support coefficient
    # contributes to the potential, the y derivative or a z derivative.
    bad = set()
    for n in range(4):
        m = tuple(n*x % 4 for x in b)
        bad.update([m, comp(m)])
        for a in A:
            bad.add(tuple((2-x-y) % 4 for x, y in zip(m, a)))
    return bad


@cache
def phase_rows():
    return [(2*sum(n), {a: sum(i*j for i, j in zip(n, a)) % 4 for a in A})
            for n in product(range(4), repeat=5)]


def symmetry(v):
    for c, phases in phase_rows():
        t = phases[next(iter(v))]
        if any(phases[a] != t for a in v):
            continue
        weights = list(phases.values())+[(c-2*t) % 4]
        if weights.count(0) > weights.count((c-t) % 4):
            return True
    return False


def read_rows(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == (HERE/"ranks.sha256").read_text().split()[0]
    for line in raw.decode().splitlines():
        r, n, q, flux = record(line)
        if q <= 23:
            v = {tuple(j-1 for j in ell): c for ell, c in flux.items()}
            yield q, r, v


def amplitudes(v):
    w = {}
    for a, (x, y) in v.items():
        c = (x, 0, y, 0)
        for _ in range(a.count(1)//2):
            c = times(c, z)
        w[a] = c
    return w


# Two disjoint pairs. Coefficients multiply in u coordinates.
def double_row(key):
    (i, j, k), (a, b, h) = [HYP[u] for u in key]
    assert len({i, j, a, b}) == 4
    return {m: ROOT[(m[i]*k+m[a]*h+int(m[i] == 2)+int(m[a] == 2)) % 4]
            for m in A if m[i]+m[j] == m[a]+m[b] == 2}


def restrict(poly, pair):
    terms = {}
    for m, weight in poly.items():
        a = list(m)
        for t in pair:
            i, j, k = HYP[t]
            power = (-1-2*k)*a[i] % 8
            for _ in range(power):
                weight = times(weight, z)
            a[j] += a[i]
            a[i] = 0
        a = tuple(a)
        terms[a] = tuple(x+y for x, y in zip(terms.get(a, (0,)*4), weight))
    return {a: w for a, w in terms.items() if any(w)}


def image(t, s, c):
    # Substitute x_i -> i^(c_i) x_{s^-1(i)} in the equation of a hyperplane.
    i, j, k = HYP[t]
    a, b = s.index(i), s.index(j)
    h = (k+c[i]-c[j]) % 4
    if a > b:
        a, b, h = b, a, (-1-h) % 4
    return HYP.index((a, b, h))


def moving_orbit():
    from itertools import permutations
    # The seed polynomial is given by its shifted exponents and the
    # powers of i multiplying them. Compute its monomial stabilizer.
    exponents = {"111100": 0, "011020": 0, "011002": 0,
                 "100120": 0, "100102": 0, "000022": 0,
                 "110011": 1, "101011": 2, "010111": 2, "001111": 3}
    seed = {tuple(map(int, key)): w for key, w in exponents.items()}
    base = (13, 33)
    assert HYP[13] == (0, 4, 1) and HYP[33] == (1, 5, 1)
    group = []
    orbit = set()
    stab = set()
    for s in permutations(range(6)):
        dest = {m: tuple(m[j] for j in s) for m in A}
        if any(dest[m] not in seed for m in seed):
            continue
        for c in product(range(4), repeat=5):
            c = c+(0,)
            if any((seed[m]+sum(a*b for a, b in zip(m, c))-seed[dest[m]]) % 4
                   for m in seed):
                continue
            group.append((dest, c))
            pair = tuple(sorted(image(t, s, c) for t in base))
            orbit.add(pair)
            if pair == base:
                stab.add((s, c))
    assert len(group) == 64 and len(orbit) == 16
    assert stab == set(product([tuple(range(6)), (1, 0, 3, 2, 5, 4)],
                               [(0,)*6, (2, 0, 0, 2, 2, 0)]))
    # On each monomial orbit, one coefficient determines all the
    # others unless its stabilizer forces it to vanish.
    pending = set(A)
    dimension = 0
    while pending:
        a = min(pending)
        images = {}
        for dest, c in group:
            w = sum(x*y for x, y in zip(a, c)) % 4
            images.setdefault(dest[a], set()).add(w)
        dimension += all(len(h) == 1 for h in images.values())
        pending.difference_update(images)
    assert dimension == 8
    # bidegrees 4+0 and 0+4 give five free coefficients. The 2+2
    # terms form a symmetric 3-by-3 array.
    binary = [m for m in product(range(5), repeat=4)
              if sum(m) == 4 and (m[0]+m[1]) % 2 == 0]
    assert len({min(m, m[2:]+m[:2]) for m in binary}) == 11
    return orbit


def check_moving(rows):
    # Indices refer to zero-based lines of the exhaustive ranks file.
    fixed = [(2, 56), (3, 59), (8, 47), (9, 47), (12, 47),
             (13, 47), (16, 29), (18, 31), (47, 48)]
    poly = {(0, 2, 0, 0, 0, 2): (1, 0, 0, 0),
            (0, 2, 1, 0, 0, 1): (0, 0, 0, 1),
            (1, 1, 0, 0, 1, 1): (0, 0, 1, 0),
            (1, 1, 1, 0, 1, 0): (0, -1, 0, 0)}
    assert set(poly) <= set(A) and all(not restrict(poly, t) for t in fixed)
    orbit = moving_orbit()
    shift = (3, 0, 0, 0, 0, 0)
    other = {tuple(sorted(image(t, tuple(range(6)), shift) for t in pair))
             for pair in orbit}
    for i, planes in [(3668, fixed), (3909, orbit), (3360, other)]:
        assert rows[i][0] == 21
        assert in_span(rows[i][2], map(double_row, sorted(planes)))
    return [3668, 3909, 3360]


def triples(rows):
    # In each entry, the positions of the triple are zero-based. The
    # exponents specify fourth roots multiplying those variables.
    table = {
        682:   ((2, 3, 5), (0, 1, 2)),
        10219: ((0, 3, 4), (0, 0, 2)),
        10220: ((0, 1, 5), (0, 2, 0)),
        10315: ((0, 2, 3), (0, 2, 0)),
        10316: ((0, 1, 5), (0, 0, 2)),
        10317: ((0, 1, 5), (0, 3, 1)),
        10318: ((0, 1, 5), (0, 2, 0)),
    }
    for j, (active, phases) in table.items():
        q, r, v = rows[j]
        assert q == 22 and len(set(active)) == 3
        sums = {}
        for a, u in v.items():
            m = tuple(a[i] for i in active)
            if sum(m) == 3:
                continue
            assert sum(m) in (1, 2, 4)
            key = tuple(a[i] for i in range(6) if i not in active), tuple(sorted(m))
            power = -sum(x*y for x, y in zip(m, phases)) % 4
            # d is constant on each group, so remove its common z^d.
            sums[key] = add(sums.get(key, (0, 0)), mul(u, ROOT[power]))
        assert all(w == (0, 0) for w in sums.values())
    return set(table)


def transpositions(rows):
    # On three active variables impose only a single interchange.
    # First and second active positions are exchanged after the twist.
    targets = {
        ((0, 5, 2), 2): [2389, 2390, 2393, 2394, 2422, 3551],
        ((1, 3, 4), 2): [3185, 3344],
        ((0, 3, 4), 2): [3360],
        ((0, 3, 4), 3): [3906, 3909],
        ((0, 3, 4), 1): [3907],
        ((0, 5, 1), 3): [8203, 9603],
    }
    result = set()
    for (active, h), ids in targets.items():
        for j in ids:
            q, r, v = rows[j]
            assert q in (21, 23)
            degree = {1: {}, 2: {}}
            for a, c in amplitudes(v).items():
                m = tuple(a[t] for t in active)
                if sum(m) == 3:
                    continue
                assert sum(m) in degree
                # Apply the inverse phase in the first active variable.
                for _ in range((-2*h*m[0]) % 8):
                    c = times(c, z)
                outside = tuple(a[i] for i in range(6) if i not in active)
                d = degree[sum(m)].setdefault(outside, {})
                key = m if sum(m) == 1 else min(m, (m[1], m[0], m[2]))
                d[key] = tuple(x+y for x, y in zip(d.get(key, (0,)*4), c))
            for d in degree[1].values():
                assert (0, 0, 1) not in d
                assert d[1, 0, 0] == tuple(-x for x in d[0, 1, 0])
            # Every degree-two projection is a multiple of one row.
            base = None
            for d in degree[2].values():
                w = {k: x for k, x in d.items() if any(x)}
                if not w:
                    continue
                if base is None:
                    base = w
                    k = next(iter(w))
                assert base.keys() == w.keys()
                assert all(times(base[k], w[l]) == times(w[k], base[l]) for l in w)
            result.add(j)
    return result


def further_planes(rows):
    v = rows[3670][2]
    assert rows[3670][:2] == (23, 63)
    pairs = [(1, 51), (2, 51), (2, 59), (3, 56), (12, 33),
             (14, 35), (16, 51), (17, 51), (44, 51)]
    poly = {(0, 2, 0, 0, 2, 0): (1, 0, 0, 0),
            (0, 2, 0, 1, 1, 0): (0, 0, 0, 1),
            (1, 1, 0, 0, 1, 1): (0, 0, 1, 0),
            (1, 1, 0, 1, 0, 1): (0, -1, 0, 0)}
    assert set(poly) <= set(A) and all(not restrict(poly, t) for t in pairs)
    assert in_span(v, map(double_row, pairs))
    return [3670]


def intersections(rows):
    d = double_row((11, 23))
    assert HYP[11] == (0, 3, 3) and HYP[23] == (1, 2, 3)
    for i in [7537, 7538]:
        q, r, v = rows[i]
        assert (q, r) == (23, 54)
        assert all(add(v.get(t, (0, 0)), d.get(t, (0, 0))) == (0, 0)
                   for t in A if t[0])
    assert sum(a[0] == 0 for a in A) == 45
    assert sum(a[0] == 2 for a in A) == 15
    assert sum(sum(a) == 4 for a in product(range(3), repeat=4)) == 19
    return [7537, 7538]


def verify(path):
    rows = list(read_rows(path))
    assert len(rows) == 11163
    proofs = {}
    for line in (HERE/"pair-sets.txt").read_text().splitlines():
        i, *keys = map(int, line.split())
        assert 0 <= i < len(rows) and i not in proofs
        assert 1 <= len(keys) <= 4 and min(keys) >= 0 and max(keys) < 60
        assert survives(tuple(keys))
        assert in_span(rows[i][2], (r for k in keys for r in columns(k)))
        proofs[i] = "product"
    for i, (q, r, v) in enumerate(rows):
        if i in proofs:
            continue
        if any(bad_axis(b).isdisjoint(v) for b in A):
            proofs[i] = "axis"
        elif symmetry(v):
            proofs[i] = "symmetry"
    for i in (3192, 3193, 3194, 9759, 9760, 9761, 9762):
        assert i not in proofs
        flat_line(amplitudes(rows[i][2]))
        proofs[i] = "line"
    for i in check_moving(rows):
        assert i not in proofs
        proofs[i] = "planes"
    for i in triples(rows):
        assert i not in proofs
        proofs[i] = "triple"
    assert all(i in proofs for i, (q, _, _) in enumerate(rows) if q <= 22)
    assert len(proofs) == 11146
    for i in transpositions(rows):
        if i in (3360, 3909):
            assert proofs[i] == "planes"
            continue
        assert i not in proofs
        proofs[i] = "transposition"
    for i in further_planes(rows):
        assert i not in proofs
        proofs[i] = "planes"
    for i in intersections(rows):
        assert i not in proofs
        proofs[i] = "intersection"
    from curve import verify_curve
    assert 2100 not in proofs and rows[2100][:2] == (23, 82)
    verify_curve(amplitudes(rows[2100][2]))
    proofs[2100] = "square"
    assert set(range(len(rows))) - proofs.keys() == {2099}
    assert sum(q == 23 for q, _, _ in rows) == 7024
    print("Classes with a positive-dimensional germ", len(proofs), Counter(proofs.values()))
    missing = Counter((q, r) for i, (q, r, _) in enumerate(rows) if i not in proofs)
    print("Outside these families (charge,rank) and number of orbits", sorted(missing.items()))
    assert 2099 not in proofs and rows[2099][:2] == (23, 90)
    from critical import isolated23, lower_rank
    a = amplitudes(rows[2099][2])
    lower_rank(a, 90)
    isolated23(a)
    print("Unique isolated orbit at minimum charge 23, minimum even isolated charge 24")
    return proofs


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
