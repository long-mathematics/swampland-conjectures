"""Verify the five-term F06 search at covering-space charge <=26.

Python 3.10+ and verify_tadpole.py, no external packages or data required.
Run python3 verify_five.py to recompute and compare the checked-in table.
Pass --write to regenerate five_term_results.csv after a successful computation.
"""

import argparse
import csv
from collections import Counter
from fractions import Fraction
from functools import cache
from io import StringIO
from itertools import permutations, product
from math import comb, gcd
from operator import itemgetter
from pathlib import Path

from verify_tadpole import (
    INDEX, LABELS, ROOT, TAU, check_cycles, check_witness, dots, graph, label,
    lifts, minimum_charge, mul, peel, period_factor, phases, residues,
    structural_bound, weight,
)

CAP = 26
RECORD = Fraction(17, 5)
WITNESS = {  # 64 A in the chi basis
    "111223": (1, 1), "112222": (0, 1), "123112": (1, -1),
    "311221": (1, -1), "321112": (1, -1),
}


def support_orbits():
    """Yield lexicographic representatives and their full coordinate orbit sizes."""
    actions = [tuple(INDEX[tuple(l[t] for t in p)] for l in LABELS)
               for p in permutations(range(6))]
    fixed = [0]*6
    for p in actions:
        todo = set(range(90))
        ways = [1]+[0]*5
        while todo:
            i = min(todo)
            length = 0
            while i in todo:
                todo.remove(i)
                length += 1
                i = p[i]
            for k in range(5, length-1, -1):
                ways[k] += ways[k-length]
        fixed = [x+y for x, y in zip(fixed, ways)]

    previous = [()]
    for size in range(1, 6):
        representatives = []
        covered = 0
        for prefix in previous:
            start = prefix[-1]+1 if prefix else 0
            for i in range(start, 90):
                s = prefix+(i,)
                key = list(s)
                get = itemgetter(*s)
                stabilizer = 0
                for p in actions:
                    image = sorted(get(p)) if size > 1 else [p[i]]
                    if image < key:
                        break
                    stabilizer += (image == key)
                else:
                    assert stabilizer and len(actions) % stabilizer == 0
                    orbit_size = len(actions)//stabilizer
                    representatives.append(s)
                    covered += orbit_size
                    if size == 5:
                        yield s, orbit_size
        assert covered == comb(90, size)
        assert fixed[size] == len(actions)*len(representatives)
        previous = representatives


@cache
def extend(group, step):
    """Adjoin a generator of order dividing four in (Z/4)^5."""
    if step in group:
        return group
    return frozenset(tuple((x+j*y) % 4 for x, y in zip(t, step))
                     for j in range(4) for t in group)


def phase_group(s):
    group = frozenset([(0,)*5])
    for d in range(6):
        step = tuple((LABELS[i][d]-LABELS[s[0]][d]) % 4 for i in s)
        group = extend(group, step)
    return ordered(group)


@cache
def ordered(group):
    return tuple(sorted(group))


def lift_by_bits(g):
    """Solve the original congruences by lifting one binary digit at a time."""
    m = len(g)
    assert m & (m-1) == 0
    rows = [tuple(v for k in h for v in ROOT[(offset-k) % 4])
            for h in g for offset in (0, 1)]
    d = len(rows[0])
    cols = [sum((x & 1) << j for j, x in enumerate(c)) for c in zip(*rows)]
    digit = {}
    for delta in product(range(2), repeat=d):
        parity = 0
        for bit, col in zip(delta, cols):
            if bit:
                parity ^= col
        digit.setdefault(parity, []).append(delta)
    current = [(0,)*d]
    a = 1
    while a < m:
        new = []
        for v in current:
            target = sum(((dots(v, row)//a) & 1) << j
                         for j, row in enumerate(rows))
            for delta in digit.get(target, ()):
                new.append(tuple(x+a*y for x, y in zip(v, delta)))
        current = new
        a *= 2
    return {tuple(zip(v[::2], v[1::2])) for v in current}


def times(x, y):
    """Multiply elements on the basis 1, i, sqrt(2), i*sqrt(2)."""
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f+2*(c*g-d*h), a*f+b*e+2*(c*h+d*g),
            a*g-b*h+c*e-d*f, a*h+b*g+c*f+d*e)


def field_rank(matrix):
    """Sparse fraction-free row elimination in Q(i,sqrt(2))."""
    pivots = {}
    zero = (0, 0, 0, 0)
    for row in matrix:
        while row:
            j = min(row)
            if j not in pivots:
                pivots[j] = row
                break
            old = pivots[j]
            a, b = old[j], row[j]
            new = {}
            for k in row.keys() | old.keys():
                if k == j:
                    continue
                u, v = times(a, row.get(k, zero)), times(b, old.get(k, zero))
                if u != v:
                    new[k] = tuple(x-y for x, y in zip(u, v))
            row = new
            if row:
                d = gcd(*(x for z in row.values() for x in z))
                if d > 1:
                    row = {k: tuple(t//d for t in z) for k, z in row.items()}
    return len(pivots)


def exact_rank(edges, s, u):
    # The five-term note derives the common normalization 2*2^(-t/4).
    entries = {}
    for k, (x, y) in zip(s, u):
        for mixed in (False, True):
            z = -y if mixed else y
            t = LABELS[k].count(2)
            entries[k, mixed] = {0: (2*x, 2*z, 0, 0),
                                 2: (0, 0, x, z), 4: (x, z, 0, 0)}[t]
    return field_rank({j: entries[k, TAU in (i, j)] for j, k in row.items()}
                      for i, row in edges.items())


def direct_graph(s):
    """Construct the 91 by 91 matrix pattern directly from the deltas in (3.25)."""
    a = {j: {} for j in range(TAU+1)}
    for i, x in enumerate(LABELS):
        for j, y in enumerate(LABELS):
            l = tuple((1-b-c) % 4 for b, c in zip(x, y))
            k = INDEX.get(l)
            if k in s:
                assert all(b+c+e == 5 for b, c, e in zip(x, y, l))
                a[i][j] = k
        if i in s:
            a[i][TAU] = a[TAU][i] = i
    return a


def search():
    # Audit both charges and the normalization of each label type.
    basis, inverse = check_cycles()
    check_witness(basis, inverse, WITNESS, 20)
    for l in LABELS:
        t = l.count(2)
        assert period_factor(l) == (0, -(2**(3+t//2)))
        assert weight(INDEX[l]) == 2**(6-t//2)
    assert Fraction(TAU+1, CAP+1) < RECORD

    out = StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["support", "orbit_size", "phase_order", "term_rank", "charge",
                     "rank", "vectors_on_representative", "labeled_vectors"])
    checked = set()
    num_residues = 0
    orbit_count = 0
    eligible = Counter()
    counts = Counter()
    labeled = Counter()
    winners = set()
    found = False
    for s, multiplicity in support_orbits():
        orbit_count += 1
        g = phase_group(s)
        if g not in checked:
            independent = lift_by_bits(g)
            assert independent == set(residues(g))
            num_residues += len(independent)
            checked.add(g)
        weights = tuple(map(weight, s))
        q_min = minimum_charge(g, weights)
        if q_min > CAP:
            continue
        assert phases(s) == g
        full = direct_graph(s)
        assert full == graph(s)
        upper = structural_bound(full)
        removed, core = peel(graph(s))
        names = tuple(map(label, s))
        hist = Counter()
        for q, u in lifts(g, weights, CAP):
            assert q.denominator == 1 and q_min <= q <= CAP
            q = int(q)
            rank = exact_rank(full, s, u)
            assert rank == removed+exact_rank(core, s, u) <= upper
            ratio = Fraction(rank, q)
            if ratio > RECORD:
                raise AssertionError(("improved", names, q, rank, u, len(g)))
            if ratio == RECORD:
                winners.add(names)
                if names == tuple(WITNESS):
                    # u = |H| P_l A_l. Compare after clearing 64.
                    b = [mul(WITNESS[name], period_factor(LABELS[i]))
                         for i, name in zip(s, names)]
                    found |= all(64*x == len(g)*y for z, w in zip(u, b)
                                 for x, y in zip(z, w))
            hist[q, rank] += 1
        assert min(q for q, _ in hist) == q_min
        for q in {q for q, _ in hist}:
            eligible[q] += 1
        for (q, rank), count in sorted(hist.items()):
            writer.writerow([" ".join(names), multiplicity, len(g), upper, q,
                             rank, count, count*multiplicity])
            counts[q, rank] += count
            labeled[q, rank] += count*multiplicity
        if upper >= RECORD*q_min:
            print("Competitive pattern", names, "term rank", upper, "removed", removed,
                  "exact (Q,r) counts", dict(hist))

    assert (orbit_count, len(checked), num_residues) == (67836, 447, 61008)
    assert winners == {tuple(WITNESS)} and found
    assert eligible == {20: 11, 24: 96}
    assert counts[20, 68] == 128 and labeled[20, 68] == 46080
    assert sum(counts.values()) == 20832 and sum(labeled.values()) == 8733600
    print(comb(90, 5), "supports,", orbit_count, "orbits,", len(checked), "phase groups")
    for q in sorted(eligible):
        ranks = [r for t, r in counts if t == q]
        print("Q", q, "orbits", eligible[q], "vectors", sum(counts[q, r] for r in ranks),
              "labeled", sum(labeled[q, r] for r in ranks), "best rank", max(ranks),
              "best ratio", Fraction(max(ranks), q))
    print("Maximum", RECORD, "with one support orbit and 128 maximizing vectors on it")
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the results CSV")
    args = parser.parse_args()
    results = search()
    target = Path(__file__).with_name("five_term_results.csv")
    if args.write:
        target.write_text(results, encoding="utf-8")
    else:
        assert target.read_text(encoding="utf-8") == results
        print("CSV matches the exhaustive search")
