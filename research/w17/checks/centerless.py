"""Independent finite checks for the level-four adjoint D4 orbifold.

Integer units are eight times the left excess weight except in the row
minimization, where they are thirty-two times the left conformal weight.
"""
from collections import Counter
from itertools import product, combinations
from math import isqrt

labels = tuple(range(4))
bits = lambda x: x.bit_count() % 2
pairs = tuple(product(labels, repeat=2))
H = tuple(product(labels, repeat=4))
L = tuple(q for q in H if sum(q) % 2 == 0)


def gauge(c, d, a):
    """Signed permutation of the four blocks."""
    return a ^ c, (-1)**bits(d & a)


def rank_mod2(vectors):
    basis = {}
    for n in vectors:
        while n:
            top = n.bit_length()-1
            if top not in basis:
                basis[top] = n
                break
            n ^= basis[top]
    return len(basis)


def actions():
    for c, d in pairs:
        for h, k in pairs:
            for a in labels:
                b, s = gauge(h, k, a)
                j, r = gauge(c, d, b)
                i, z = gauge(c ^ h, d ^ k, a)
                assert j == i and r*s == (-1)**bits(d & h)*z
        assert sum(gauge(c, d, a)[1] for a in labels if c == 0) == 4*(c == d == 0)
        assert all(gauge(c, d, a ^ c)[1]*gauge(c, d, a)[1] ==
                   (-1)**bits(c & d) for a in labels)
    # End(W) is resolved into one line per character, with only one trivial.
    chars = {tuple(bits((c & k) ^ (d & h)) for c, d in pairs)
             for h, k in pairs}
    assert len(chars) == 16
    for c, d in pairs:
        g, h = c % 2, c // 2
        s, t = d % 2, d // 2
        flips = [h, g, g ^ h]*2
        ordinary = [g, h, h, s, t, 0]
        dual = [g, h, h, 0, 0, 0]
        fixed = [i for i, f in enumerate(flips) if not f]
        assert any(ordinary[i] for i in fixed) == bool(c or d)
        both = sum(ordinary[i]*dual[i] for i in fixed)
        assert both == bool(c)
        # Eight transverse right fermions, including the parity operation.
        for parity in (0, 1):
            negatives = sum(f ^ parity for f in flips+[0, 0])
            assert (4*both-negatives) % 8 == 0
    # Squarefree restrictions of the 1-, 2- and 3-factor anomalies.
    for n in (4, 5):
        masks = [m for m in range(1, 1 << n) if m.bit_count() <= 3]
        vs = [sum(int((m & j) == m) << j for j in range(1 << n)) for m in masks]
        assert rank_mod2(vs) == len(masks)
        for m in masks:
            for j in range(1 << n):
                assert bits(m & j) == sum((-2)**(a.bit_count()-1)
                    for a in masks if a & m == a and a & j == a)
    print("Pauli lifts modulo scalar, free shifts, 32 cyclic tests and mixed ranks passed.")


def row_min(v, sector):
    """P_j lies in Z + v_j/4 + sector/2. Retain each sum separately."""
    dp = {0: 0}
    for vj in v:
        new = {}
        for s, cost in dp.items():
            for z in range(-4, 5):
                a = 4*z+vj+2*sector
                new[s+a] = min(new.get(s+a, 10**6), cost+a*a)
        dp = new
    return [(dp[4*q]-4*q*q)//4 for q in labels]


def excess(q):
    o = sum(t % 2 for t in q)
    return 3*o+4*min(q.count(0), q.count(2))


def row_tests():
    types = [(0,)*4, (0, 0, 2, -2), (1, 1, -1, -1), (1, -1, 1, -1)]
    rows = [[row_min(v, s) for s in range(2)] for v in types]
    assert rows[0] == [[0, 3, 4, 3], [4, 3, 0, 3]]
    assert rows[1][0] == rows[1][1] == [2, 1, 2, 1]
    for row in rows[2:]:
        assert row[0] == row[1] == [1, 2, 1, 2]
    for q in L:
        n = sum(i*i for i in q)
        o = sum(i % 2 for i in q)
        assert min(sum(row[i] for i in q) for row in rows[0]) == excess(q)
        if excess(q) > 8:
            assert (n-o) % 4 == 0
            for c, d in pairs[1:]:
                kind = 1 + bits(c & d)
                for row in rows[kind]:
                    assert sum(row[i] for i in q)+2*bool(c) >= 8-o
    # For equality in the untwisted sector, check the chosen occupation
    # numbers in every lift modulo two of the integral four-block shift.
    for q in L:
        if excess(q) != 8:
            continue
        for k in product(range(2), repeat=4):
            P = [tuple(k[i]+int(q[i] == 2 and a < 2) for i in labels)
                 for a in labels]
            for d in labels:
                assert sum(sum(P[a]) for a in labels if bits(d & a)) % 2 == 0
            for c in labels[1:]:
                if all(P[a] == P[a ^ c] for a in labels):
                    assert sum(sum(P[a]) for a in labels if a < (a ^ c)) % 2 == 0
    print("Row minima and untwisted equality projections passed.", sorted(Counter(
        excess(q) for q in L).items()))


def threshold(n, o, R):
    # n = |q|^2, delta = o/8.  Pass if R <= 2(sqrt(n/8)+sqrt(o/8)).
    b = 2*R*R-n-o
    return b <= 0 or b*b <= 4*n*o


def winding_test():
    for R in range(6, 104, 2):
        for o in (2, 4):
            for n in range(6 if o == 2 else 4, 3*R*R+33, 8):
                two_M = (n-o)//4
                w = R*R//2
                m = -min(two_M, w)
                if (two_M+m) % 2:
                    m += 1
                assert (two_M+m) % 2 == 0 and two_M+m >= 0
                # n/8-M=o/8, multiply through by 8R^2.
                cost = 2*((w+m)**2+4)
                assert (cost <= o*R*R) == threshold(n, o, R)
                if threshold(n, o, R):
                    assert 8*R*R*((two_M+m)//2)+2*((m-w)**2+4) <= n*R*R
    print("All-winding lower test and projected witness agree at 49 even radii.")


def subgroups():
    passing = set(q for q in L if excess(q) <= 8)
    def add(q, x):
        return tuple((a+b) % 4 for a, b in zip(q, x))
    def grow(A, x):
        B = set(A)
        for _ in range(3):
            B.update(add(q, x) for q in tuple(B))
            if not B <= passing:
                return None
        return frozenset(B)
    pool = {frozenset([(0,)*4])}
    while True:
        new = {B for A in pool for x in passing-A if (B := grow(A, x))}
        if new <= pool:
            break
        pool |= new
    maximal = {A for A in pool if not any(A < B for B in pool)}
    predicted = {frozenset(q for q in L if all(i % 2 == 0 for i in q))}
    for i, j in combinations(labels, 2):
        predicted.add(frozenset(q for q in L if q[i] == q[j] and q[i] % 2 == 0))
    assert len(maximal) == 7 and predicted == maximal
    assert {len(A) for A in maximal} == {16}
    print("Passing subgroups by size", sorted(Counter(map(len, pool)).items()),
          "with seven maximal.")


def count_failures(R):
    """Convolve signed coordinate squares, tracking residues without Weyl reduction."""
    bound = 2*R**2
    counts = Counter({(0, 0, 0): 1})
    for _ in range(4):
        fresh = Counter()
        for (n, o, z), a in counts.items():
            k = isqrt(bound-n)
            for x in range(-k, k+1):
                fresh[n+x*x, o+(x % 2), z+int(x % 4 == 0)] += a
        counts = fresh
    fails = Counter()
    for (n, o, z), a in counts.items():
        if not (o == 4 or (o == 2 and z == 1)):
            continue
        if not threshold(n, o, R):
            fails[o] += a
    return fails[2], fails[4]


if __name__ == "__main__":
    actions()
    row_tests()
    winding_test()
    subgroups()
    for R in [6, 14, 24]:
        f = count_failures(R)
        print("Radius", R, "misses by odd count (2,4)", f, "total", sum(f))
