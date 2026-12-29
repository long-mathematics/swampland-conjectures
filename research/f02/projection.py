"""Exact checks for the projection count, using SymPy 1.14.

The tests illustrate the general spectral and sieve arguments in projection.md.
They do not use a numerical eigensolver or an assumption on random labels.
"""
from itertools import product, combinations
from math import prod
from random import Random

import sympy as s

R = s.kronecker_product(*[s.Matrix([[0, 1], [-1, 0]])]*2)
I = s.eye(4)


def star(m):
    return R*m.T*R


def columns(m):
    d = star(m)*m
    return (m, m*d, star(m.adjugate()), m*d*d)


def covariance():
    g = s.kronecker_product(s.Matrix([[1, 3], [0, 1]]), s.Matrix([[1, 0], [3, 1]]))
    h = s.kronecker_product(s.Matrix([[2, 1], [1, 1]]), s.Matrix([[0, -1], [1, 0]]))
    assert star(g)*g == I and star(h)*h == I
    rng = Random(96233)
    ranks = []
    for j in range(6):
        m = s.Matrix(4, 4, [rng.randrange(-3, 4) for _ in range(16)])
        if j % 2:
            m[0, :] = m[2, :]
        cols = columns(m)
        assert columns(g*m*star(h)) == tuple(g*c*star(h) for c in cols)
        ranks.append(s.Matrix.hstack(*(c.reshape(16, 1) for c in cols)).rank())
    assert max(ranks) == 4
    print('Covariance including singular maps. Ranks', ranks)


def diagonal():
    x = s.symbols('x0:4')
    v = s.Matrix([[a, a**3, prod(b for b in x if b != a), a**5] for a in x])
    det = s.factor(v.det(method='domain-ge'))
    expected = prod(x[i]**2-x[j]**2 for i, j in combinations(range(4), 2))
    assert s.expand(det**2-expected**2) == 0
    z = s.symbols('z')
    t = [x[0]*x[j]+prod(x[i] for i in range(1, 4) if i != j) for j in range(1, 4)]
    e = [sum(prod(c) for c in combinations(x, i)) for i in range(1, 5)]
    a, b, c, d = e
    resolvent = z**3-b*z**2+(a*c-4*d)*z+4*b*d-a*a*d-c*c
    assert s.expand(resolvent-prod(z-y for y in t)) == 0
    print('Degree-12 alternating determinant and cubic pairing resolvent')


def mod_primes():
    # Enumerate all possible characteristic polynomials of the required
    # splitting type at small odd primes. Test the resolvents over the field.
    for p in [3, 5, 7, 11, 13]:
        count = 0
        for u, v, w in product(range(p), repeat=3):
            if any((x**3+u*x*x+v*x+w) % p == 0 for x in range(p)):
                continue
            for y in range(1, p):
                a, b, c, d = y-u, v-y*u, y*v-w, -y*w
                if pow(d, (p-1)//2, p) != 1:
                    continue
                assert all((j**3-b*j*j+(a*c-4*d)*j+4*b*d-a*a*d-c*c) % p
                           for j in range(p))
                count += 1
        assert 6*count == (p**3-p)*(p-1)
        subgroup = (p*(p*p-1))**2//2
        assert count*subgroup**2*300 > 4*p**16
        print('prime', p, 'good spectra', count)


def cusp():
    a, c, b, ap, cp, x = s.symbols('A C B A1 C1 x')
    high = b+a*x
    other = b*cp/c+ap*x
    assert s.expand(c*other-cp*high-(c*ap-cp*a)*x) == 0
    # Rates are in powers of the radius 8*sqrt(L).
    assert 15+s.Rational(1, 18)+s.Rational(10, 12) == 16-s.Rational(1, 9)
    assert 15+2*s.Rational(1, 3) == 16-s.Rational(1, 3)
    print('Cusp collision identity and error exponents')


if __name__ == '__main__':
    covariance()
    diagonal()
    mod_primes()
    cusp()
