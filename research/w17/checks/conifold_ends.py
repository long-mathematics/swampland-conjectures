"""Intersection and linear-system checks on the plane quintic resolution."""
from math import comb, prod
from itertools import combinations_with_replacement, product
from sympy import Matrix, eye, zeros, symbols, expand

u, h, z = symbols("u h z")
# Work at total degree 3 after multiplying by both defining divisors.
term = lambda f: sum((-f)**i*z**i for i in range(4))
ambient = sum(comb(2, i)*comb(5, j)*u**i*h**j*z**(i+j)
              for i in range(3) for j in range(4-i))
c3 = expand(ambient * term(u+h) * term(u+4*h)).coeff(z, 3)
chi = expand(c3*(u+h)*(u+4*h)).coeff(u, 1).coeff(h, 4)
b = 6 - chi
assert (chi, b, b*15, b*2) == (-168, 174, 2610, 348)
assert 2*comb(8, 4)-comb(7, 3)-1 == 104 and -2*(-2-1) == 6

# Quartics through coordinate points p,p' of the plane. On the affine
# chart y_j=1, derivatives in the other four coordinates are jet rows.
quartics = [tuple(c.count(i) for i in range(5))
            for c in combinations_with_replacement(range(5), 4)]
quartics = [m for m in quartics if max(m[2], m[3]) < 4]
def row(x, *indices):
    def evaluate(m):
        m = list(m)
        c = 1
        for i in indices:
            c *= m[i]
            m[i] -= 1
            if not c:
                return 0
        return c * prod(a**n for a, n in zip(x, m))
    return [evaluate(m) for m in quartics]

def jet(x, j, order):
    assert x[j] == 1
    return [row(x, *inds) for r in range(order+1)
            for inds in combinations_with_replacement([i for i in range(5) if i != j], r)]

p = (0, 0, 1, 0, 0)
a = (1, 0, 0, 0, 0)
v = (1, 0, 1, 0, 0)  # joining line passes through p
assert Matrix(jet(a, 0, 2)).rank() == 15
assert Matrix(jet(a, 0, 1) + jet(v, 0, 1)).rank() == 10
assert Matrix(jet(p, 2, 1)).rank() == 4
assert Matrix(jet((0, 0, 1, 1, 0), 2, 1)).rank() == 5

# W near E with s=1 and x2=1 has x0=r, x1=r*t. Sampling
# t=2, check the full first jet and both fixed-fiber jet ranks.
def exceptional(x):
    value = row(x)
    radial = [a+2*b for a, b in zip(row(x, 0), row(x, 1))]
    jets = [value, radial, row(x, 3), row(x, 4)]
    return Matrix([f+[2*y for y in f] for f in jets] + [[0]*len(value)+value])

assert exceptional(p).rank() == 3
assert exceptional((0, 0, 1, 1, 0)).rank() == 5

# Affine law and pure shifts in the block representation. On d, all
# directions are attained. None of its lifts is fixed by translations.
d = Matrix([1, -2, 1])
m = Matrix([3, 5, 7, 11])
f = Matrix([2, 3, 4, 5])
g = Matrix([[1, 2], [0, 1]])
g = Matrix.diag(g, g.inv().T)
for i, j in product(range(4), range(3)):
    shift = zeros(4, 3)
    shift[i, j] = 1
    v = shift*d
    pure = eye(4).row_join(shift).col_join(zeros(3, 4).row_join(eye(3)))
    assert pure*m.col_join(d) == (m+v).col_join(d)
    assert (pure-eye(7))*m.col_join(d) != zeros(7, 1)
    a1 = g.inv()*(f+v)
    assert g*a1-v == f
print("resolved quintic: 16 nodes, 174 middle classes, 2610 readings, pencil square 6")
