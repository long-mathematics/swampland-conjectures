"""Exact check of one cubic-sextic flux. Pure Python 3.10+, no network."""
from functools import cache
from itertools import product
from math import prod
from pathlib import Path

D = (3, 3, 3, 6, 6, 6)
A = tuple(6//d for d in D)
ONE = (1,)*6
ROOT = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
REGULAR = [l for l in product(*(range(1, d) for d in D))
           if sum(b*j for b, j in zip(A, l)) % 6 == 3]
MARGINAL = [l for l in REGULAR if sum(b*j for b, j in zip(A, l)) == 15]
# C_l = A_l / sqrt(6) in the basis (1, omega), omega^2 = omega - 1.
FLUX = {tuple(map(int, t)): (a, b) for t, a, b in [
    ("111144", 12, 12), ("111315", -9, 18), ("111324", 3, -6),
    ("111342", -15, 12), ("111351", -9, 18), ("111522", 12, -24),
    ("112313", 18, -9), ("121133", -9, 18), ("211331", 18, -9),
    ("222111", 36, 36)]}
STAR = (2, 2, 2, 1, 1, 1)


def wedge():
    omit = set(range(142, 150)) | set(range(163, 175)) | set(range(188, 200))
    labels = product(*(range(d-1) for d in D[:-1]))
    return [n+(0,) for j, n in enumerate(labels) if j not in omit]


@cache
def delta(diff):
    def term(r):
        return (-1)**r * prod({0: 1, 1: -1}.get((j-r) % d, 0)
                              for j, d in zip(diff, D))
    return sum(term(r) for r in range(6))


def pairing(m, n):
    return delta(tuple((y-x) % d for x, y, d in zip(m, n, D)))


def determinant(rows):
    """Bareiss elimination with integer division and row swaps."""
    a = [list(row) for row in rows]
    n = len(a)
    sign = prev = 1
    for j in range(n-1):
        i = next(i for i in range(j, n) if a[i][j])
        if i != j:
            sign = -sign
            a[i], a[j] = a[j], a[i]
        row = a[j]
        for b in a[j+1:]:
            for k in range(j+1, n):
                b[k], rem = divmod(b[k]*row[j]-b[j]*row[k], prev)
                assert rem == 0
        prev = row[j]
    return sign*a[-1][-1]


def lattice(ns):
    I = [[pairing(m, n) for n in ns] for m in ns]
    assert all(I[i][j] == -I[j][i] for i in range(168) for j in range(168))
    assert determinant(I) == 4
    parents = [[(0, 0, a)+n for n in product(range(3), repeat=3)] for a in (0, 1)]
    J = [[0, -1], [1, 0]]
    for i, j in product(range(2), repeat=2):
        assert sum(pairing(m, n) for m in parents[i] for n in parents[j]) == 2*J[i][j]
    cross = [[sum(pairing(m, n) for n in group) for group in parents] for m in ns]
    assert all(x % 2 == 0 for row in cross for x in row)
    K = [row + [x//2 for x in col] for row, col in zip(I, cross)]
    K += [[-row[i]//2 for row in cross] + J[i] for i in (0, 1)]
    assert determinant(K) == 1
    return I


def angles(n, l):
    return sum(b*j*t for b, j, t in zip(A, l, n))


def fourier(ns, N, M, l):
    """Sum (N - omega M) omega^(-n.S_l) in Z[omega]."""
    a = b = 0
    for n, x, y in zip(ns, N, M):
        r, s = ROOT[-angles(n, l) % 6]
        a += x*r + y*s
        b += x*s - y*(r+s)
    return a, b


def charge_and_type(ns, I, N, M):
    q = sum(x*b*y for x, row in zip(N, I) for b, y in zip(row, M))
    assert q == 36
    c = {l: t for l in REGULAR if (t := fourier(ns, N, M, l)) != (0, 0)}
    assert c == FLUX and c.keys() <= set(MARGINAL)
    assert c[STAR] != (0, 0)
    # In S units there are 6 units in a marginal monomial. The twisted
    # state has charge 1/3 in each sextic and zero in each cubic.
    eligible = [l for l in MARGINAL
                if all(2*t + b*(j-1) == 6-2*b
                       for j, b, t in zip(l, A, (0, 0, 0, 2, 2, 2)))]
    assert eligible == [STAR]
    print("Integral flux, regular determinant 4, extended determinant 1")
    print("Charge", q, "support", len(c), "twisted coefficient", c[STAR])
    return c


def det_mod(a, p):
    a = [row[:] for row in a]
    d = 1
    for i in range(len(a)):
        k = next(j for j in range(i, len(a)) if a[j][i] % p)
        if i != k:
            d = -d
            a[k], a[i] = a[i], a[k]
        v = a[i][i] % p
        d = d*v % p
        inv = pow(v, -1, p)
        for row in a[i+1:]:
            t = row[i]*inv % p
            if t:
                for j in range(i+1, len(a)):
                    row[j] = (row[j] - t*a[i][j]) % p
    return d


def hessian(c, p, w, s, u):
    assert all(p % i for i in range(2, p))
    assert (w*w-w+1) % p == (s*s-3) % p == (u**3-2) % p == 0
    factors = [None, s*pow(u, -1, p), 1, 1, 2*pow(s, -1, p), u**4*pow(s, -1, p)]

    def period(l):
        return prod((1-pow(w, b*j, p))*factors[b*j] for b, j in zip(A, l)) % p

    H = [[0]*84 for _ in range(84)]
    for i, a in enumerate(MARGINAL):
        x, y = c.get(a, (0, 0))
        H[i][83] = H[83][i] = (x+(1-w)*y)*period(a) % p
        for j, b in enumerate(MARGINAL):
            L = tuple(r+t-1 for r, t in zip(a, b))
            ell = tuple(d-z for d, z in zip(D, L))
            if ell in c:
                x, y = c[ell]
                H[i][j] = (x+w*y)*period(L) % p
    assert H == [list(row) for row in zip(*H)]
    return H


def from_periods(ns, N, M, p, w, s, u):
    """Differentiate the original integral periods, without a Fourier support test."""
    factors = (0, s*pow(u, -1, p), 1, 1, 2*pow(s, -1, p), u**4*pow(s, -1, p))
    diff = 2*w-1
    powers = [pow(w, i, p) for i in range(6)]

    @cache
    def moment(L, mixed):
        coef = 1
        for b, j in zip(A, L):
            t = b*j
            if t % 6 == 0:
                return 0
            coef *= (1-powers[t % 6])*factors[t % 6]
            for r in range(t % 6, t, 6):
                coef *= r*pow(6, -1, p)
        h = sum((diff*y if mixed else x-w*y)*powers[angles(n, L) % 6]
                for n, x, y in zip(ns, N, M))
        return coef*h % p

    assert moment(ONE, False) == moment(ONE, True) == 0
    other = []
    for a in MARGINAL:
        assert moment(a, False) == 0
        row = [moment(tuple(j+k-1 for j, k in zip(a, b)), False) for b in MARGINAL]
        other.append(row+[moment(a, True)])
    return other+[[row[-1] for row in other]+[0]]


def check():
    assert len(REGULAR) == 168 and len(MARGINAL) == 83
    ns = wedge()
    data = Path(__file__).with_name("regular.txt").read_text().strip()
    N, M = [list(map(int, block.split())) for block in data.split("\n\n")]
    assert len(ns) == len(N) == len(M) == 168
    c = charge_and_type(ns, lattice(ns), N, M)
    for p, w, s, u, expected in [(109, 64, 49, 103, 21), (157, 13, 72, 116, 28)]:
        H = hessian(c, p, w, s, u)
        assert H == from_periods(ns, N, M, p, w, s, u)
        assert det_mod(H, p) == expected
        print("Untwisted plus axiodilaton determinant modulo", p, "=", expected)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
