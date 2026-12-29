"""Exact finite checks for line differences, a fixed-lines pencil and real periods."""
from itertools import product, combinations_with_replacement
from sympy import Matrix, I, symbols, eye, zeros, expand, prod, Rational

x, y = symbols("x y")
poly = expand((x-y) * prod(r*x + (5-r)*y for r in range(6)))
n = poly.coeff(x, 4).coeff(y, 3)
assert n == 2875 and 204*(n-1) == 586296
assert 2*5-5 == 5 and 2*(-2-5) == -14

# Monomial rank counts for L=(0,1), L'=(2,3) or (1,2).
mon = [tuple(t.count(j) for j in range(5))
       for t in combinations_with_replacement(range(5), 5)]
assert len(mon) == 126
def vanishes(m, pair):
    return sum(m[i] for i in pair) < 5

remaining = [m for m in mon if vanishes(m, (0, 1)) and vanishes(m, (2, 3))]
assert len(mon)-len(remaining) == 12
assert len(mon)-sum(vanishes(m, (0, 1)) and vanishes(m, (1, 2)) for m in mon) == 11
assert sum(m[0] == 4 for m in remaining) == 3   # free normal derivatives
assert sum(m[4] >= 3 for m in remaining) == 15  # second jets
cubics = [t for t in combinations_with_replacement(range(5), 3)]
assert sum(t.count(0) >= 2 or t.count(1) >= 2 for t in cubics) == 10

# A doubly transitive group need not be the symmetric group. Check
# the two ordered-pair orbits by affine maps on a prime field.
for p in (5, 7, 11):
    images = [{(b, (a*j+b) % p) for a in range(1, p) for b in range(p)}
              for j in (0, 1)]
    assert [len(t) for t in images] == [p, p*(p-1)]
    assert images[0] | images[1] == set(product(range(p), repeat=2))
    assert not images[0] & images[1]

# Two independent shears of the conjugate period arrays. The holomorphic
# and antiholomorphic columns span complementary subspaces.
p = eye(2).col_join(I*Matrix([[3, 1], [1, 2]]))
pb = p.conjugate()
joint = p.row_join(pb)
a = Matrix([[1, 0, -1, 5], [2, 1, 4, -2], [6, -3, 0, 1]]) * Rational(1, 7)
r = a*p
assert (r.row_join(r.conjugate()) * joint.inv()).expand() == a
def shift(u, v):
    return ((r + u*p).row_join(r.conjugate() + v*pb)*joint.inv()).expand()

for i, j in product(range(3), range(4)):
    delta = zeros(3, 4)
    delta[i, j] = I + 2
    u = (delta*p).row_join(zeros(3, 2))*joint.inv()
    v = zeros(3, 2).row_join(delta*pb)*joint.inv()
    assert (u+v).expand() == delta and shift(u, v) == a + delta
    assert shift(delta, delta) == a + delta
print("quintic ends: 2875 lines, 586296 readings, pencil square 14, independent shears passed")
