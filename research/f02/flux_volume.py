"""Exact checks for the pure four-slot count in threefold.md, using SymPy.

Run from the repository root. No numerical quadrature or floating arithmetic.
"""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
import sympy as s


def cusp():
    # Coordinates after ordinary upper unipotent translation, with the
    # central slot first. Recompute from the tensor action, not the formula.
    a, c1, c2, c3, b1, b2, b3, d = s.symbols('a c1 c2 c3 b1 b2 b3 d')
    x = s.symbols('x0:4')
    h = {(0,): a, (2, 3): c1, (1, 3): c2, (1, 2): c3,
         (0, 1): b1, (0, 2): b2, (0, 3): b3, (1, 2, 3): d}
    def coeff(t):
        return sum(v*s.prod(x[j] for j in set(t)-set(w))
                   for w, v in h.items() if set(w) <= set(t))
    assert [coeff(t) for t in [(), (1,), (2,), (3,)]] == [0]*4
    assert [coeff(t) for t in list(h)[:4]] == [a, c1, c2, c3]
    targets = list(h)[4:]+[(0, 2, 3), (0, 1, 3), (0, 1, 2), (0, 1, 2, 3)]
    j = s.Matrix([coeff(t) for t in targets]).jacobian((b1, b2, b3, d)+x)
    assert s.factor(j.det(method='domain-ge')**2 - (2*d*b1*b2*b3)**2) == 0
    words = [t for k in range(5) for t in combinations(range(4), k)]
    q = sum((-1)**len(w)*coeff(w)*coeff(sorted(set(range(4))-set(w))) for w in words)
    assert s.expand(q - 2*(b1*c1+b2*c2+b3*c3-a*d)) == 0
    print('Unipotent charge and eight-dimensional boundary Jacobian')


def bulk():
    B = s.Matrix([[0, 1], [-1, 0]])
    R = s.kronecker_product(B, B)
    # Unnormalized orthogonal columns. U/sqrt(2) is the change of basis.
    U = s.Matrix([[1, 0, 1, 0], [0, 1, 0, 1], [0, -1, 0, 1], [1, 0, -1, 0]])
    assert U.T*U == 2*s.eye(4) and U.T*R*U == 2*s.diag(1, 1, -1, -1)
    generators = [s.diag(1, -1), s.Matrix([[0, 1], [1, 0]])]
    pair = []
    for j in range(2):
        for gen in generators:
            k = [s.eye(2), s.eye(2)]
            k[j] = gen
            g = U.T*s.kronecker_product(*k)*U/2
            assert g[:2, :2].is_zero_matrix and g[2:, 2:].is_zero_matrix and g == g.T
            pair.append(g)
    gram = s.Matrix([[s.trace(m[:2, 2:]*n[2:, :2]) for m in pair] for n in pair])
    assert gram == 2*s.eye(4)
    a, b, c, d = s.symbols('a b c d')
    A = s.diag(a, b, c, d)
    def vector(M):
        return s.Matrix(list(M[:2, 2:])+list(M[2:, :2]))
    T = s.Matrix.hstack(*[vector(g*A) for g in pair], *[vector(-A*g) for g in pair])
    expected = 16*s.prod(x*x-y*y for x in (a, b) for y in (c, d))
    assert s.factor(T.det(method='domain-ge')**2-expected**2) == 0
    print('Orthogonal frames and bulk determinant including the factor 16')


def integral():
    # Each entry is the skew moment with indices 0 <= i < j <= 3.
    u, w = s.symbols('u w')
    a = s.zeros(4)
    for i, j in combinations(range(4), 2):
        h = (1-u)**(j-i)-u**(j-i)
        g = (1-2*u)*(1-u*(1-u) if j-i == 3 else 1)
        assert s.expand(h-g) == 0
        a[i, j] = s.factorial(i+j)*s.integrate(
            2*w**(2*i)*(1-w*w if j-i == 3 else 1), (w, 0, s.Rational(1, 2)))
    pf = a[0, 1]*a[2, 3]-a[0, 2]*a[1, 3]+a[0, 3]*a[1, 2]
    assert pf == s.Rational(1, 4)
    # Independent check of the change to ordered squared singular values.
    p, q = s.symbols('p q', positive=True)
    r, t = (s.sqrt(p)+s.sqrt(q))/2, (s.sqrt(p)-s.sqrt(q))/2
    jac = s.Matrix([r, t]).jacobian([p, q]).det()
    density = s.simplify(-2*16*s.pi**2*r*t*jac)
    assert s.simplify(density-s.pi**2*(p-q)/s.sqrt(p*q)) == 0
    # Coefficients are multiplied by 8! below.
    arch = (s.pi/3)**4/256*16*(s.pi**2/2)**2*24*pf
    cusp = s.Rational(2, 256)*(2*s.zeta(2))**4
    assert arch == 12*cusp
    assert 6**4*(arch+4*cusp) == 2*s.pi**8
    print('Pfaffian', pf, 'ordinary coefficient', arch, 'one cusp', cusp)


@lru_cache(None)
def spans(rows):
    return s.Matrix(rows).rank() == 4 if len(rows) >= 4 else False


def cells():
    # Independent dyadic grid check of the continuous inequalities.
    rows = [(1,)+t for t in product((-1, 1), repeat=3)]
    totals = [0]*5
    for r in range(1, 11):
        for rev in combinations_with_replacement(range(2*r+2), 4):
            e = tuple(reversed(rev))
            a, b, c, d = e
            sig = [sum(x*y for x, y in zip(e, w)) for w in rows]
            good = tuple(w for w, x in zip(rows, sig) if abs(x) <= r)
            assert spans(good) == (a+b-c-d <= r and b+c+d-a <= r)
            if not spans(good):
                continue
            m = 8-len(good)
            totals[m] += 1
            val = sum(max(0, abs(x)-r) for x in sig)-2*sum(e)
            assert val == [-2*sum(e), -sum(e)-r, -2*d-2*r,
                           a+b-c-d-3*r, 2*a-4*r][m],(r,e,m,sig,val)
            if m == 4:
                assert good == tuple(w for w in rows if sum(w[1:]) < 0)
                assert sum(r+x*(-1 if sum(w[1:]) == -1 else 1)
                           for w, x in zip(rows, sig) if w in good) == -val
    print('Spanning cells by number of missing pairs', totals)


if __name__ == '__main__':
    cusp()
    bulk()
    integral()
    cells()
