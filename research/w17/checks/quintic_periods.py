"""Finite checks for the two-model calculation. No numerical period tests."""
from itertools import combinations, product
from math import comb
from sympy import Matrix, eye, zeros, symbols, expand, I

# Chern class, independent coefficient lists, Betti ranks and Lie dimensions.
assert comb(9, 4) - 1 == 125
assert Matrix([[1, I], [1, -I]]).rank() == 2
euler = 5 * sum(comb(5, j) * (-5) ** (3-j) for j in range(4))
n = 4 - euler
assert (euler, n, 2*n, 2*comb(n+1, 2)+1) == (-200, 204, 408, 41821)

# Congruence squaring works without symplectic or semisimple restrictions.
# At level one it can fail, even on a scalar.
for entries in product(range(4), repeat=4):
    u = Matrix(2, 2, entries)
    for j in (2, 3, 7):
        g = eye(2) + 2**j * u
        error = (g*g-eye(2))/2**(j+1) - u
        assert all(x % 2 == 0 for x in error)
assert ((1 + 2)**2 - 1)//4 % 2 != 1

# Representative four-dimensional slice and conjugation control.
d = 4
p, pbar = (Matrix(symbols(key + "0:4")) for key in ("x", "y"))
q, r = (Matrix(symbols(key + "0:4")) for key in ("a", "b"))
det = expand(q.dot(p)*r.dot(pbar) - q.dot(pbar)*r.dot(p))
assert Matrix(d, d, lambda i, j: det.coeff(p[i]).coeff(pbar[j])) == q*r.T-r*q.T
c = Matrix.diag(1, 1, -1, -1)
form = zeros(2).row_join(eye(2)).col_join((-eye(2)).row_join(zeros(2)))
assert c*c == eye(4) and c.T*form*c == -form
for sign in (1, -1):
    v = Matrix.hstack(*(c - sign*eye(4)).nullspace())
    assert v.cols == 2 and v.T*form*v == zeros(2)

# Directions and their linear factors in two disjoint blocks. Valuation
# rows see a single direction. The sign-character matrix separates them.
directions = [eye(d).col(j) for j in range(d)] + [
    Matrix([1, 1, 0, 0]), Matrix([0, 2, -1, 1]), Matrix([-1, 2, 1, 3])]
factors = [(v.col_join(zeros(d, 1)), zeros(d, 1).col_join(v)) for v in directions]
for u, v in combinations(sum((list(t) for t in factors), []), 2):
    assert u.row_join(v).rank() == 2
m = len(directions)
signs = Matrix(list(product([-1, 1], repeat=m)))
assert signs.T*signs == 2**m * eye(m)
print("quintic periods: 204+204, group dimension 41821, congruences and signs passed")
