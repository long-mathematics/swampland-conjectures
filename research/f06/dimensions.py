"""Check lower bounds on the dimensions of the closed solution germs."""
from collections import Counter
from functools import cache
from itertools import permutations, product
from pathlib import Path
import sys

from flat import (A, HERE, HYP, ROOT, add, columns, double_row, in_span,
                  mul, read_rows)

# Lower bounds by minors over the residue field.
P, Z = 1009, 192
assert all(P % j for j in range(2, 32)) and pow(Z, 4, P) == P-1


def rank(rows):
    basis = {}
    for a in rows:
        v = {k: x % P for k, x in a.items() if x % P}
        while v:
            j = min(v)
            t = v[j]
            if j not in basis:
                basis[j] = {k: x*pow(t, -1, P) % P for k, x in v.items()}
                break
            for k, x in basis[j].items():
                y = (v.get(k, 0)-t*x) % P
                if y:
                    v[k] = y
                else:
                    v.pop(k, None)
    return len(basis)


def unit(i):
    return tuple(int(t == i) for t in range(6))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def linear(h):
    if isinstance(h, int):
        i, j, k = HYP[h]
        return [(i, 1), (j, -pow(Z, -1-2*k, P))]
    active, phases = h
    return [(i, pow(Z, 2*k, P)) for i, k in zip(active, phases)]


@cache
def multiples(hs):
    rows = []
    for a in product(range(3), repeat=6):
        if sum(a) != 4-len(hs):
            continue
        row = {a: 1}
        for h in hs:
            v = {}
            for b, x in row.items():
                for i, t in linear(h):
                    if b[i] < 2:
                        m = add6(b, unit(i))
                        v[m] = (v.get(m, 0)+x*t) % P
            row = v
        rows.append(row)
    return rank(rows)


def add6(a, b):
    return tuple(x+y for x, y in zip(a, b))


def block(h):
    if isinstance(h, int):
        return columns(h)
    active, phases = h
    rows = []
    for i in range(6):
        if i in active:
            continue
        v = {}
        for m in permutations(range(3)):
            inv = sum(x > y for j, x in enumerate(m) for y in m[j+1:])
            a = list(unit(i))
            for j, t in zip(active, m):
                a[j] = t
            v[tuple(a)] = ROOT[(2*inv+dot(m, phases)) % 4]
        rows.append(v)
    return rows


def subtract(v, i, j, k=0):
    row = double_row((i, j))
    t = ROOT[(k+2) % 4]
    w = v.copy()
    for a, x in row.items():
        w[a] = add(w.get(a, (0, 0)), mul(t, x))
    return {a: c for a, c in w.items() if c != (0, 0)}


def symmetry(v, perm, phases, constant):
    s, n, c = tuple(map(int, perm)), tuple(map(int, phases)), int(constant)
    assert sorted(s) == list(range(6)) and len(n) == 6 and all(0 <= j < 4 for j in n)
    w = (2*sum(n)+c) % 4
    assert w
    g = {a: tuple(a[i] for i in s) for a in A}
    for a, u in v.items():
        assert v[g[a]] == mul(u, ROOT[(c+dot(a, n)) % 4])
    # One coefficient per consistent monomial cycle for either eigenspace.
    d = int((w+c) % 4 == 0) - int(c % 4 == 0)
    pending = set(A)
    while pending:
        a = min(pending)
        l, k = 0, 0
        while a in pending:
            pending.remove(a)
            l += 1
            k += dot(a, n)
            a = g[a]
        d += int(k % 4 == 0) - int((k-w*l) % 4 == 0)
    return d


def omitted(v):
    return any(all(a[i] == 0 for a in v) for i in range(6))


def simultaneous():
    # Two codimension-two subspaces with a three-dimensional intersection.
    pair = [(38, 57), (41, 52)]
    assert [[HYP[k] for k in t] for t in pair] == [
        [(2, 3, 2), (4, 5, 1)], [(2, 4, 1), (3, 5, 0)]]
    rows = []
    for i, j in product(range(6), repeat=2):
        row = {}
        for t in pair:
            a = [3*x+y for x, y in zip(unit(i), unit(j))]
            w = 1
            for k in t:
                x, y, h = HYP[k]
                w = w*pow(Z, (-1-2*h)*a[x], P) % P
                a[y] += a[x]
                a[x] = 0
            row[t, tuple(a)] = w
        rows.append(row)
    assert rank(rows) == 23
    return 90-(35+35-15)+23


def need(q):
    return 91-45*q//11


def verify(path):
    rows = {j: (q, v) for j, (q, _, v) in enumerate(read_rows(path)) if q < 22}
    assert len(rows) == 2392
    found = {}

    def accept(i, d, desc):
        assert i not in found and d >= need(rows[i][0]), (i, d, desc)
        found[i] = (d, desc)

    for line in (HERE/"pair-sets.txt").read_text().splitlines():
        i, *keys = map(int, line.split())
        if i in rows and (d := multiples(tuple(keys))) >= need(rows[i][0]):
            assert in_span(rows[i][1], (r for k in keys for r in columns(k)))
            accept(i, d, "product")
    for i, (q, v) in rows.items():
        if i not in found and need(q) <= 29 and omitted(v):
            accept(i, 29, "omission")
    for line in (HERE/"symmetries.txt").read_text().splitlines():
        j, s, n, c, *rest = line.split()
        i = int(j)
        v = rows[i][1]
        if rest:
            v = subtract(v, *map(int, rest))
            accept(i, symmetry(v, s, n, c)-1-19, "double and symmetry")
        else:
            accept(i, symmetry(v, s, n, c), "symmetry")

    for i, t in [(1353, (18, 48)), (3668, (47, 51, 2)),
                 (4199, (32, 48)), (4376, (17, 48))]:
        assert omitted(subtract(rows[i][1], *t))
        accept(i, 29-19, "double and omission")
    assert in_span(subtract(rows[3770][1], 44, 48), columns(20))
    accept(3770, 45-19, "double and pair")
    for i, ts in [(3335, [(44, 48)]), (3690, [(8, 20), (44, 48)]),
                  (3910, [(44, 48), (2, 37), (5, 24)])]:
        assert in_span(rows[i][1], map(double_row, ts))
        accept(i, 90-19*len(ts), "doubles")
    a = simultaneous()
    for i in (7421, 7432, 7439, 7444, 7446):
        v = subtract(subtract(rows[i][1], 38, 57), 41, 52)
        if i == 7421:
            assert not v
            accept(i, a, "joint")
        else:
            assert in_span(v, columns(59))
            accept(i, a+45-90, "joint and pair")

    x = ((1, 4, 5), (0, 2, 0))
    y = ((0, 4, 5), (0, 3, 2))
    triples = {10436: (x,), 10831: (((2, 4, 5), (0, 2, 0)),),
               3101: (44, ((0, 4, 5), (0, 2, 2))),
               10218: (((1, 4, 5), (0, 0, 2)), ((3, 4, 5), (0, 2, 2))),
               10275: (18, y), 10276: (16, y), 10427: (0, x), 10428: (0, x)}
    for i, hs in triples.items():
        assert in_span(rows[i][1], (u for h in hs for u in block(h))), i
        accept(i, multiples(hs), "alternating")

    from reflections import check, two_doubles
    for i in check(rows):
        accept(i, 60-16-30, "reflection and quadratic forms")
    accept(2015, two_doubles(rows), "reflection and two doubles")

    remaining = sorted(set(rows)-found.keys())
    print(len(found), "orbits satisfy the dimension bound", Counter(c for _, c in found.values()))
    print("Remaining", [(q, [i for i in remaining if rows[i][0] == q]) for q in (20, 21)])
    assert remaining == [3192, 3193, 3194, 3195, 3769]
    return found


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
