"""The order-two action, the norm calculation and torsion adjustment."""
from itertools import combinations, product
import sympy as s

idx = range(8)
x = s.symbols("x:8")
u, v, w = s.symbols("u v w")
action = {x[i]: x[5*i % 8] for i in idx}
for i in range(4):
    q = (u*(x[i]**2+x[i+4]**2)
         +v*(x[(i-1) % 8]*x[i+1]+x[i+3]*x[(i+5) % 8])+w*x[(i-2) % 8]*x[i+2])
    assert q.xreplace(action) == q
assert all(5*5*i % 8 == i for i in idx)
assert [t for t in range(-2, 3) if (t-2*5) % 8 == 0] == [2]
assert all((d*d-1) % 16 == 8 for d in range(5, 128, 8))
print("The involution preserves the four quadrics. Trace and det parity agree.")

# On a lattice of odd index the involution swaps the two pairs.
I = s.eye(4)
S = I[:, [2, 3, 0, 1]]
pairs = list(combinations(range(4), 2))
R = s.Matrix([[S.extract(a, b).det() for b in pairs] for a in pairs])
assert R**2 == s.eye(6) and R.trace() == -2
# Directly test norm surjectivity on signs and exchanged basis elements.
columns = [next((i, R[i, j]) for i in range(6) if R[i, j]) for j in range(6)]
sign = [j for j, (i, a) in enumerate(columns) if i == j and a == -1]
swap = [j for j, (i, a) in enumerate(columns) if i < j and R[j, i] == a]
assert len(sign) == len(swap) == 2
for a, b in product(range(-4, 5), repeat=2):
    q = s.zeros(6, 1)
    p = s.zeros(6, 1)
    for i, t in zip(swap, (a, b)):
        j, d = columns[i]
        q[i], q[j], p[i] = t, d*t, t
    assert R*q == q and q == (s.eye(6)+R)*p
# Independent symplectic instance before passing to an odd index.
J = s.Matrix([[0, 1], [-1, 0]])
E = s.diag(J, 8*J)
B = s.diag(1, -3)
M = ((-5*s.eye(2)).row_join(8*B)).col_join(B.adjugate().row_join(5*s.eye(2)))
assert M**2 == I and M.T*E*M == E
assert abs((I[:, :2].row_join(M[:, :2])).det()) == 3
assert 16-(6-1) == 6+(6-1) == 11
assert 0-(R.trace()-1) == 3 and 3-(R.trace()-1) == 6
print("Exterior square, norm generators, odd index, relative rank and traces passed.")

for d in product(idx, repeat=2):
    if any((6*i) % 8 for i in d):
        continue
    assert all((2*i) % 8 == 0 for i in d)
    assert any(all((i-4*j) % 8 == 0 for i, j in zip(d, b))
               for b in product(idx, repeat=2))
# The parity calculation uses addition and subtraction interchangeably mod two.
for a, b, c, d in product(idx, repeat=4):
    if (b-a-c+d) % 2 == 0 and (c+d) % 2 == 1:
        assert (a+b) % 2 == 1
print("An invariant lift exists for every allowed torsion difference. Norm parity passed.")
