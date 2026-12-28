"""Fifth-root traces in the relative anomaly test for the free cone."""
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, eye, zeros


# Multiplication by z on Q[z]/Phi_5.
Z = Matrix([[0, 0, 0, -1], [1, 0, 0, -1], [0, 1, 0, -1], [0, 0, 1, -1]])
I = eye(4)
assert Z**5 == I and sum((Z**i for i in range(5)), zeros(4)) == zeros(4)


def eta(m, q, signature=False):
    a = (Z + I if signature else Z**3) * (Z - I).inv()
    return F(-(Z**(-q % 5) * a**m).trace() / 5)


tables = [[eta(m, q) * 5 for q in range(5)] for m in range(1, 4)]
assert tables == [[0, -1, -2, 2, 1], [2, 0, -1, -1, 0], [0, 1, 1, -1, -1]]
assert [5*eta(3, q, True) for q in range(5)] == [0, -5, -3, 3, 5]
assert all((eta(2, q) - eta(2, 0) + F(2*q*q, 5)) % 1 == 0 for q in range(5))

# Dirac eta has the opposite sign to the positive Weyl anomaly.
# For the Maxwell eta term choose kappa=-1 and self-dual V+.
fermions = (1,)*6 + (-1,)*5 + (-2,)*5
vectors = (1, 1, 2, 2)
for a in (1, 2, 3, 4):
    f = -sum(eta(3, a*q) for q in fermions)
    v = sum(eta(3, a*q, True) for q in vectors) / 4
    assert (f+v) % 1 == 0
    assert f % 1 and v % 1
    print("holonomy", a, "Weyl", f, "Maxwell eta", v, "sum", f+v)
assert Matrix([[5*eta(3, a*q) for q in (1, 2)] for a in (1, 2)]).det() % 5

# On the cycle, the 3rd mixed moment factors through the discriminant.
lap = Matrix(5, 5, lambda i, j: 2 if i == j else -int((i-j) % 5 in (1, 4)))
assert lap.rank() == 4 and lap[:4, :4].det() == 5
assert all(x % 5 == 1 for x in lap**2)
for first in product(range(5), repeat=4):
    x = (*first, -sum(first))
    mom = sum(x[i]**2 - x[i]*x[i-1] for i in range(5))
    assert (mom - 3*sum(i*t for i, t in enumerate(x))**2) % 5 == 0
print("All 625 residues of the split torus checked")
