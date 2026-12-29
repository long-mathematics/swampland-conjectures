"""Produce integer input for enumerate.cpp. Standard library, no floating point."""
from itertools import product, permutations

LABELS = sorted([a for a in product(range(3), repeat=6) if sum(a) == 4],
                key=lambda a: (a.count(1), a))
A = range(15)
B = range(15, 75)
C = range(75, 90)
PAIRS = [tuple(j for j, x in enumerate(a) if x == 2) for a in LABELS[:15]]
POWERS = [(1, 0), (1, 1), (0, 2), (-2, 2), (-4, 0), (-4, -4), (0, -8)]


def newton(beta):
    # Entry (x,y) represents x+iy in a numerator after multiplication
    # of the Newton coefficient by (1+i)^D.
    costs = ((0,), (0, 1), (0, 2, 3))
    ds = [sum(costs[a][a]-costs[a][b] for a, b in zip(alpha, beta))
          if all(a >= b for a, b in zip(alpha, beta)) else -1
          for alpha in LABELS]
    D = max(ds)
    assert 0 < D <= 6
    return D, [POWERS[D-d] if d >= 0 else (0, 0) for d in ds]


def binary(row):
    return sum(((r+i) % 2) << j for j, (r, i) in enumerate(row))


def kernel(rows):
    # Eliminate the 60 middle coordinates first. Each pivot row contains
    # exactly one pivot. Setting a free coordinate to one gives a column
    # of the kernel parametrization.
    rows = rows[:]
    order = [*B, *A, *C]
    pivots = []
    for j in order:
        k = len(pivots)
        t = next((i for i in range(k, len(rows)) if rows[i] >> j & 1), None)
        if t is None:
            continue
        rows[k], rows[t] = rows[t], rows[k]
        for i in range(len(rows)):
            if i != k and rows[i] >> j & 1:
                rows[i] ^= rows[k]
        pivots.append(j)
    assert len(pivots) == 50 and not any(rows[50:])
    return [(1 << j) + sum(1 << p for p, row in zip(pivots, rows) if row >> j & 1)
            for j in order if j not in pivots]


def write(stream):
    def put(*args):
        print(*args, file=stream)

    assert len(LABELS) == 90
    rows = [binary(newton(b)[1]) for b in product(range(3), repeat=6) if sum(b) < 4]
    assert len(rows) == 78
    space = kernel(rows)
    assert len(space) == 40
    assert all((x & h).bit_count() % 2 == 0 for x in space for h in rows)
    for j, x in enumerate(space):
        a, b, c = x & 32767, (x >> 15) & ((1 << 60)-1), x >> 75
        if j < 16:
            assert not a and not c
        elif j < 25:
            assert a and not c
        else:
            assert not a and c == 1 << (j-25)
        put(a, b, c)

    # Copied separately from the binary code. After the first step these
    # 21 numerator rows suffice as necessary tests. All survivors are
    # verified independently by evaluation on the phase grid.
    indices = [()] + [(i,) for i in range(5)] + PAIRS
    tests = []
    for b in indices:
        D, row = newton(tuple(int(i in b) for i in range(6)))
        assert D == [6, 4, 3][len(b)]
        tests.append(row)
        put(*(n for pair in row for n in pair))
    # Check the column groups used in the enumerator.
    masks = [binary(row) for row in tests]
    assert masks[0] == 32767
    for t in range(15):
        mask = sum(1 << j for j in B
                   if tuple(i for i, a in enumerate(LABELS[j]) if a == 1) == PAIRS[t])
        assert mask == masks[6+t] and mask.bit_count() == 4
    for i in range(5):
        h = masks[i+1]
        for j in range(15):
            if i in PAIRS[j]:
                h ^= masks[j+6]
        assert h == sum(1 << j for j in A if i in PAIRS[j])

    for alpha in LABELS:
        put(*alpha)
    for p in permutations(range(6)):
        action = [LABELS.index(tuple(a[j] for j in p)) for a in LABELS]
        assert sorted(action) == list(range(90))
        put(*action)


if __name__ == "__main__":
    import sys
    write(sys.stdout)
