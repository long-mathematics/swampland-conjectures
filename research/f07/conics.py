"""Exact verification of the three-conic certificate in conics.md.

Python 3 and NumPy. Uses full interpolation grids at both roots of
w^2+w+1 over each of eight primes. All loops are deterministic.
"""
import gzip
import itertools
import math
from pathlib import Path

import numpy as np

if not __debug__:
    raise RuntimeError("run with assertions enabled")

primes = [(134217757, 52809822), (134217781, 56944925),
          (134217799, 113097333), (134217823, 39526832),
          (134217877, 105860917), (134217931, 114529954),
          (134217943, 82395230), (134217973, 133274148)]
triples = list(itertools.combinations_with_replacement(range(6), 3))
pairs = list(itertools.combinations_with_replacement(range(6), 2))
axes = [0, 1, 4]
out = [2, 3, 5]
nodes = list(itertools.combinations_with_replacement(range(3), 2))


def read():
    # Each line lists the three coefficients indexed by the exponent of h.
    with gzip.open(Path(__file__).with_name("conics.txt.gz"), "rt") as f:
        data = np.array([list(map(int, line.split())) for line in f], dtype=np.int64)
    assert np.max(data) < 2**31 and np.min(data) > -2**31
    size = 2*11*18*7*7
    A = data[:size].reshape(2, 11, 18, 7, 7, 3)
    C = data[size:].reshape(2, 56, 22, 10, 10, 3)
    assert not A[:, 0, 17].any()
    assert abs(A[:, 0]).sum() < 2**23 and abs(A[:, 1:]).sum() < 2**28
    assert abs(C).sum() < 2**42
    return A, C


def transform(C, w, p, bounds):
    # C indexed by field component, form coefficient, q,k,l,h.
    # Evaluate q in blocks to limit memory. A dot product has <=22 terms.
    data = (C[0] + w*C[1]) % p
    for count in tuple(bounds[:0:-1]):
        n = data.shape[-1]
        V = np.array([[pow(a, j, p) for a in range(count)] for j in range(n)],
                     dtype=np.int64)
        data = np.moveaxis((data @ V) % p, -1, 1)
    # data now indexed by coefficient, k,l,h,q
    for start in range(0, bounds[0], 6):
        q = range(start, min(bounds[0], start+6))
        V = np.array([[pow(a, j, p) for a in q] for j in range(data.shape[-1])],
                     dtype=np.int64)
        yield start, (data @ V) % p


def adj(H, p):
    # The six entries of a symmetric three-by-three matrix in row order.
    a, b, c, d, e, f = H
    return [(d*f-e*e) % p, (c*e-b*f) % p, (b*e-c*d) % p,
            (a*f-c*c) % p, (b*c-a*e) % p, (a*d-b*b) % p]


def dot(x, y, p):
    return (x[0]*y[0]+x[1]*y[1]+x[2]*y[2]) % p


def test_split(C, w, p):
    # T_{ijk} = third derivatives in the six formal conic variables.
    # The pivot matrix M is Hess(C|axes) at the first coordinate point.
    lookup = {perm: (j, 6 if len(set(t)) == 1 else 2 if len(set(t)) == 2 else 1)
              for j, t in enumerate(triples) for perm in itertools.permutations(t)}
    for start, vals in transform(C, w, p, (85, 37, 37, 9)):
        def T(i, j, k):
            row, factor = lookup[i, j, k]
            return vals[row].ravel()*factor

        H = [[T(i, axes[j], axes[k]) for j, k in nodes] for i in axes]
        M = H[0]
        A, B, C0, D, E, F = adj(M, p)
        det = dot([A, B, C0], M, p)
        value = M[0] % p
        if start == 0:
            assert det[0] != 0 and value[0] != 0

        # All bordered four-by-four minors of the derivative matrix with
        # this fixed pivot. No division, including at singular samples.
        weights = []
        for i in out:
            z = [T(i, 0, j) for j in axes]
            weights.append([dot(z, v, p) for v in ([A, B, C0], [B, D, E], [C0, E, F])])
        for j, k in pairs:
            if j == 0 and k in axes:
                continue
            row = [T(i, j, k) for i in axes]
            for i, y in zip(out, weights):
                assert np.array_equal(det*T(i, j, k) % p, dot(y, row, p))

        # The ten triangular grid points (1,s,t) determine a ternary cubic.
        for s in range(4):
            for t in range(4-s):
                if not s+t:
                    continue
                a, b, c, d, e, f = [(x+s*y+t*z) % p for x, y, z in zip(*H)]
                hd = dot([a, b, c], adj([a, b, c, d, e, f], p), p)
                val = (a+2*s*b+2*t*c+s*s*d+2*s*t*e+t*t*f) % p
                assert np.array_equal(det*val % p, hd*value % p)

class Field:
    """Broadcast residues. Reduce after each operation."""
    def __init__(self, v):
        self.v = v % self.p

    def __add__(self, other):
        return Field(self.v + (other.v if isinstance(other, Field) else other % self.p))

    __radd__ = __add__

    def __mul__(self, other):
        return Field(self.v * (other.v if isinstance(other, Field) else other % self.p))

    __rmul__ = __mul__

    def __neg__(self):
        return Field(-self.v)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __pow__(self, n):
        assert 0 <= n <= 4
        y = Field(1)
        for _ in range(n):
            y = y*self
        return y


def forms(X, Y, Z, q, k, l, w):
    U, V = X+q*Y+Z, Y+q*X+Z
    L, H = X+w*Y+w*Z, X+w*Y+w**2*q*Z
    S = X**3+Y**3+Z**3-3*q*X*Y*Z
    A = U*((Y+w**2*q*X+w*Z)*(Y+w*q*X+w**2*Z)
           - (1-q**3)*(3*k*X*X+3*k*k*X*V+k**3*V*V))
    B = (X+w*q*Y+w**2*Z)*((X+w**2*q*Y+w*Z)*V
           + (w*q*q+q-w-1)*(3*l*L*L+9*l*l*L*H+9*l**3*H*H))
    g = 1+q+q*q
    a = -3*k*g*(1+(1+2*q)*k+g*k*k)
    b = -3*l*g*(2+w+3*l*(3+2*w+w*q)+9*l*l*(1+w+w*q))
    return S, A, B, a, b


def test_nodes(w, p):
    # Each cubic only involves its own parameter. Evaluate both on one grid.
    Field.p = p
    q = Field(np.arange(21, dtype=np.int64)[:, None])
    k = l = Field(np.arange(13, dtype=np.int64)[None, :])
    w = Field(w)
    Y = (q+k*(3*q**2+5*q+1)+k**2*(3*q**3+10*q**2+10*q+4)
         + k**3*(q**4+5*q**3+9*q**2+8*q+4))
    Z = (q+k*(4*q**2+3*q+2)+k**2*(5*q**3+7*q**2+10*q+5)
         + k**3*(2*q**4+4*q**3+9*q**2+7*q+5))
    X = (1+k*(5*q+4)+k**2*(10*q**2+10*q+7)+k**3*(6*q**3+9*q**2+9*q+3))
    PA = X, Y, Z
    y = (q*(-w-1)+l*(q**2*(1-4*w)+q*(-11*w-10)-3*w)
         + l**2*(q**3*(3*w+3)+q**2*(15-27*w)+q*(-36*w-21)-21*w+3)
         + l**3*(q**3*(18*w+18)+q**2*(36-36*w)+q*(9-36*w)-27*w+18))
    z = (q*w+l*(-3*q**2+q*(8*w-5)+w-1)
         + l**2*(q**2*(-15*w-33)+q*(12*w-33)+3*w-15)
         + l**3*(-9*q**3*w+q**2*(-45*w-63)+q*(-18*w-63)-9*w-36))
    x = (1+q*w+l*(-3*q**2+q*(13*w+2)+5*w+10)
         + l**2*(-24*q**2+q*(54*w+3)+27*w+21)+l**3*(-54*q**2+q*(54*w-27)+27*w))
    PB = y-w*x, z-x, x
    for r, pt in enumerate([PA, PB]):
        def value(P):
            s, A, B, a, b = forms(*P, q, k, l, w)
            return (A-a*s, B-b*s)[r]
        assert not value(pt).v.any()
        for index in range(3):
            def step(j):
                z = list(pt)
                z[index] += j
                return value(z)
            deriv = 18*step(1)-9*step(2)+2*step(3)
            assert not deriv.v.any()


def test_identity(A, C, w, p):
    Field.p = p
    bounds = (35, 13, 13, 5)
    for (j, a), (i, c) in zip(transform(A, w, p, bounds),
                            transform(C, w, p, bounds)):
        assert i == j
        q = Field(np.arange(j, j+a.shape[-1], dtype=np.int64))
        k = Field(np.arange(13, dtype=np.int64)[:, None, None, None])
        l = Field(np.arange(13, dtype=np.int64)[None, :, None, None])
        h = Field(np.arange(5, dtype=np.int64)[None, None, :, None])
        r = Field(a[0])
        n = 1+2*h
        g = n*(1-q**3)**2
        # Coefficients of the forms in (X,Y,Z) are ordered by increasing
        # powers of X, then Y. The grid X=1, Y+Z<=6 determines a sextic.
        for y in range(7):
            for z in range(7-y):
                S, L, M, alpha, beta = forms(Field(1), Field(y), Field(z), q, k, l, Field(w))
                delta4 = (2*S+n*(alpha*M+beta*L))**2-4*n*(2+n*alpha*beta)*L*M
                mon = [z*z, y*z, y*y, z, y, 1]
                cube = [y**m*z**(3-j-m) for j in range(4) for m in range(4-j)]
                J = Field(sum(x*v for x, v in zip(a[1:], cube)))
                R = Field(sum(x*mon[b]*mon[d]*mon[e] for x, (b, d, e) in zip(c, triples)))
                assert not (r*delta4-J**2+8*g*R).v.any()


def central(A, C):
    assert np.array_equal(A[0, :, 0, 0, 0, 0], [1, -2, 0, 0, 2, 0, 0, 0, 0, 0, 2])
    assert not A[1, :, 0, 0, 0, 0].any()
    # Product over i modulo three of the linear forms obtained from
    # (X-w^i Z)(Y-w^(i+1) Z). Each entry gives sign and exponent of w.
    expected = np.zeros((2, 56), dtype=np.int64)
    lines = [{0: (1, 2*i+1), 1: (-1, i), 3: (-1, i+1), 4: (1, 0)} for i in range(3)]
    for idx in itertools.product(*lines):
        s, t = zip(*(line[j] for line, j in zip(lines, idx)))
        coeff = [(1, 0), (0, 1), (-1, -1)][sum(t) % 3]
        expected[:, triples.index(tuple(sorted(idx)))] += math.prod(s)*np.array(coeff)
    assert np.array_equal(C[:, :, 0, 0, 0, 0], expected)


def main():
    A, C = read()
    central(A, C)
    assert len(set(p for p, _ in primes)) == 8
    for p, root in primes:
        assert 2**27 < p < 2**28 and all(p % i for i in range(2, math.isqrt(p)+1))
        assert 0 < root < p-1 and (root**2+root+1) % p == 0
        for w in (root, p-1-root):
            test_nodes(w, p)
            test_identity(A, C, w, p)
            test_split(C, w, p)
            print("Checked at", p, w, flush=True)
    print("Both embeddings checked on every grid. Product of primes > 2^216.")


if __name__ == "__main__":
    main()
