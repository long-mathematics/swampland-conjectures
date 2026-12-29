"""Exact integral Hodge count in four independent hexagonal elliptic slots.
Python 3.10+, no external packages. Basis, square cutoff and ranks verified here.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

# Row coordinates in lexicographic tensor order, indices zero through fifteen.
# A unimodular minor and the kernel test below certify this proposed basis.
M = [[0, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 0],
     [0, 0, 0, 1, 0, 0, -1, 0, 0, -1, 0, 0, 1, 0, 0, 0],
     [0, 0, 0, 0, -1, -1, 0, -1, 1, 1, 0, 1, 0, 0, 0, 0],
     [0, 0, -1, -1, 1, 1, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0],
     [0, -1, 0, -1, 1, 0, 1, 0, 0, 0, 0, -1, 0, 0, 1, 0],
     [-1, -1, 0, 0, 0, -1, 0, 0, -1, -1, -1, -1, 0, -1, 0, -1]]
A = ((-1, 2), (-2, 1))
# Commutators [diag(1,-1),A] and [E_12,A].
tangent = [((0, 4), (4, 0)), ((-2, 2), (0, 2))]


def apply(op, v, i):
    # Apply a matrix to slot i, numbering slots from the least significant bit.
    result = [0]*16
    for j in range(16):
        if j & (1 << i):
            continue
        k = j+(1 << i)
        result[j], result[k] = [a*v[j]+b*v[k] for a, b in op]
    return result


def circle(v):
    return [sum(row) for row in zip(*(apply(A, v, i) for i in range(4)))]


def Q(v, w):
    return sum((-1)**i.bit_count()*a*b for i, (a, b) in enumerate(zip(v, w[::-1])))


def eliminate(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    r, prod = 0, 1
    for j in range(len(a[0])):
        k = next((i for i in range(r, len(a)) if a[i][j]), None)
        if k is None:
            continue
        if k != r:
            a[k], a[r] = a[r], a[k]
            prod *= -1
        prod *= a[r][j]
        for i in range(r+1, len(a)):
            if a[i][j]:
                t = a[i][j]/a[r][j]
                a[i] = [x-t*y for x, y in zip(a[i], a[r])]
        r += 1
    return r, prod if r == len(a) == len(a[0]) else 0


def rank_at(v):
    return eliminate([apply(Z, v, i) for i in range(4) for Z in tangent])[0]


def verify():
    unit = [[int(i == j) for j in range(16)] for i in range(16)]
    assert eliminate([circle(v) for v in unit])[0] == 10
    assert all(not any(circle(v)) for v in M)
    assert abs(eliminate([v[:6] for v in M])[1]) == 1
    G = [[Q(v, w) for w in M] for v in M]
    for k in range(1, 7):
        assert eliminate([row[:k] for row in G[:k]])[1] > 0
    D = eliminate(G)[1]
    assert D == 243
    for j in range(6):
        minor = [row[:j]+row[j+1:] for row in G[:j]+G[j+1:]]
        assert eliminate(minor)[1]/D == Fraction(2, 3)
    # Each squared coefficient is at most 6 times (G^{-1})_jj = 4.
    tally = Counter()
    for x in product(range(-2, 3), repeat=6):
        q = sum(x[i]*x[j]*G[i][j] for i in range(6) for j in range(6))
        if 0 < q <= 6:
            v = [sum(a*b for a, b in zip(x, col)) for col in zip(*M)]
            assert Q(v, v) == q and not any(circle(v))
            tally[q, rank_at(v)] += 1
    assert tally == {(4, 4): 54, (6, 8): 72}
    v = [[2, 1, 1, 1, 2][i.bit_count()] for i in range(16)]
    assert Q(v, v) == 6 and not any(circle(v)) and rank_at(v) == 8
    print("Hodge rank 6, determinant", D)
    print("Counts by (square, real differential rank):", dict(tally))


if __name__ == "__main__":
    verify()
