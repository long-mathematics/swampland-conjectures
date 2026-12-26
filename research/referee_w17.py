"""Independent W17 checks of the signed model and curvature-component algebra.

Python 3, standard library only. No project imports or finite-precision data.
"""
from collections import Counter
from itertools import combinations, product


def central(t):
    return (0, 1, -1)[t % 3]


def character(row, f):
    return central(sum(a * b for a, b in zip(row, (1, *f))))


def sheets(row, i0):
    """Return physical site labels and signed endpoint counts on each sheet."""
    a, b, c, d = row
    if c or d:
        profiles = [row]
    elif a or b:
        profiles = [(0, 0, 1, 0), (a, b, -1, 0)]
    else:
        profiles = []
    sites = list(product(range(3), repeat=3))
    net = Counter()
    orientation = Counter()
    for t, profile in enumerate(profiles):
        for sign in (-1, 1):
            fibre = [f for f in sites if character(profile, f) == sign]
            assert len(fibre) == 9
            assert Counter(f[0] for f in fibre) == {0: 3, 1: 3, 2: 3}
            total = 0
            for f in fibre:
                z = -sign * central(f[0] - i0)
                if t == 0 and a and not (b or c or d) and character(profiles[1], f) == sign:
                    z *= -2
                assert (z + sign * (f[0] - i0)) % 3 == 0
                total += z
                orientation[f] += sign
                net[f] += z
            assert total == 0
    assert sum(net.values()) == 0
    assert all(central(orientation[f]) == character(row, f) for f in sites)
    residues = [central(-character(row, f) * (f[0] - i0)) for f in sites]
    assert all(central(net[f]) == r for f, r in zip(sites, residues))
    return sum(map(abs, net.values())), residues


def certify_wall():
    for i0 in range(3):
        sizes = Counter()
        enlarged = Counter()
        for row in product(range(3), repeat=4):
            cost, residues = sheets(row, i0)
            # Dual certificate. Fix theta to the sign of the signed excess / 3.
            # As sum n_f=0 including any free ends, sum (|n_f|+theta*n_f)
            # equals the cost after netting. The minima occur at one of the
            # nearest representatives on either side of zero.
            excess = sum(residues)
            t = (excess > 0) - (excess < 0)
            dual = sum(min(3 * abs(z) + t * z for z in (r - 3, r, r + 3)) for r in residues)
            assert dual == 3 * cost
            if row[-1] == 0:
                sizes[cost] += 1
            enlarged[cost] += 1
        assert sizes == {0: 1, 12: 22, 18: 2, 24: 2}
        assert enlarged == {0: 1, 12: 76, 18: 2, 24: 2}
        print("shift", i0, "27 restricted", sorted(sizes.items()), "81 affine", sorted(enlarged.items()))


def wedge(*lists):
    """Expand exterior products of linear forms with integer coefficients."""
    terms = Counter()
    for block in product(*(vec.items() for vec in lists)):
        labels, coeff = zip(*block)
        if len(set(labels)) < len(labels):
            continue
        inversions = sum(a > b for a, b in combinations(labels, 2))
        value = (-1) ** inversions
        for c in coeff:
            value *= c
        terms[''.join(sorted(labels))] += value
    return terms


def scaled(vec, c=-1):
    return Counter({k: c * x for k, x in vec.items()})


def clean(v):
    return {k: x for k, x in sorted(v.items()) if x}


def matrix(seq):
    M = [[Counter() for _ in range(4)] for _ in range(4)]
    for (i, j), s in zip(combinations(range(4), 2), seq):
        M[i][j] = Counter({s.upper(): 1 if s.isupper() else -1})
        M[j][i] = scaled(M[i][j])
    return M


def certify_tube():
    plus = matrix('XYZZyX')
    minus = matrix('UVWwVu')
    F = [[Counter() for _ in range(4)] for _ in range(4)]
    for i, j in product(range(4), repeat=2):
        F[i][j].update(plus[i][j])
        F[i][j].update(minus[i][j])
    for (i, j), (a, b) in zip(combinations(range(4), 2), ('YZ', 'ZX', 'XY')):
        comm = Counter()
        for k in range(4):
            comm.update(wedge(F[k][i], plus[k][j]))
            comm.subtract(wedge(F[k][j], plus[k][i]))
        assert clean(comm) == clean(scaled(wedge(Counter(a), Counter(b)), 4))
    # The Cartan three-form is alternating. Each polarized coefficient below
    # equals Q(h_p,h_q)/2 before integration, after the d_A^- term vanishes.
    A = Counter({'VXZ': 1, 'WXY': -1})
    B = Counter({'VXY': 1, 'WXZ': 1})
    C = Counter({'UYZ': 1})
    for p, q in product(range(2), repeat=2):
        h = Counter()
        for i, j in combinations(range(4), 2):
            h.update(wedge(minus[i][j], plus[p][i], plus[q][j]))
            h.update(wedge(minus[i][j], plus[q][i], plus[p][j]))
        expected = scaled(B, -2) if p != q else scaled(A, 2 * (-1) ** p)
        if p == q:
            expected.subtract(scaled(C, 2))
        assert clean(h) == clean(expected)
    # For a null direction h_1, the last three mixed equations read
    # [B_i,A_j] - [B_j,A_i] = 0 up to row signs and reordering.
    a = 'XYZ'
    b = 'UVW'
    for i in range(1, 4):
        h = Counter()
        for k in range(4):
            h.update(wedge(minus[i][k], plus[0][k]))
        j, k = [t for t in range(3) if t != i-1]
        g = wedge(Counter(b[j]), Counter(a[k]))
        g.subtract(wedge(Counter(b[k]), Counter(a[j])))
        assert clean(h) in (clean(g), clean(scaled(g)))
    print("Three Weitzenbock brackets, full horizontal Hessian and null-direction equations verified.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled')
    certify_wall()
    certify_tube()
