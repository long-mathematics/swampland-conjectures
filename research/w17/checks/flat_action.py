"""Monodromy action on flat differences. The example loops test the algebra only."""
from collections import Counter
from itertools import combinations, product
from math import gcd, lcm
import sympy as s

J = s.Matrix([[0, 1], [-1, 0]])
E = s.diag(J, 8*J)
I = s.eye(4)
basis = [I[:, j] for j in range(4)]
wedge_slots = list(combinations(range(4), 2))


def wedge(x, y):
    return s.Matrix([x[i]*y[j]-x[j]*y[i] for i, j in wedge_slots])


def tensor(x, y):
    return (x[0]*y[0] % 8, (x[0]*y[1]+x[1]*y[0]) % 8, x[1]*y[1] % 8)


def zero(t):
    return all(a % 8 == 0 for a in t)


# A spanning sample with primitive Picard-Lefschetz variation.
vectors = [basis[0], basis[1], basis[0]+basis[2], basis[1]+basis[3]]
assert abs(s.Matrix.hstack(*vectors).det()) == 1
left, right = [], []
for v in vectors:
    p = v.T*E
    M = I+v*p
    assert M.T*E*M == E and (M-I)**2 == s.zeros(4)
    assert I-M.inv() == M-I
    A = s.Matrix.hstack(*[wedge(M[:, i], M[:, j]) for i, j in wedge_slots])-s.eye(6)
    for k, (i, j) in enumerate(wedge_slots):
        assert A[:, k] == wedge(v, p[i]*basis[j]-p[j]*basis[i])
    # Eight times the edge values for the four ordered tensor generators.
    Q = s.Matrix.hstack(*[wedge((M-I)*g/8, h)
                          for g, h in product(basis[2:], repeat=2)])
    assert all(a.is_Integer for a in Q)
    left.append(A)
    right.append(Q)
A, Q = s.Matrix.vstack(*left), s.Matrix.vstack(*right)
# The quotient by real vertex values is tested with integral linear functionals.
forms = [v.T*lcm(*(int(a.q) for a in v)) for v in A.T.nullspace()]
D = s.Matrix.vstack(*forms)*Q
rows = [tuple(int(a) for a in row) for row in D.tolist()]
for x in product(range(8), repeat=4):
    annihilated = all(sum(a*b for a, b in zip(row, x)) % 8 == 0 for row in rows)
    assert annihilated == zero((x[0], x[1]+x[2], x[3]))
# The alternating generator is an actual real coboundary.
alt = Q*s.Matrix([0, 1, -1, 0])
assert alt == A[:, -1]/8 or alt == -A[:, -1]/8
print("Meridian contraction and the exact tensor kernel on a spanning sample passed.")

G = list(product(range(8), repeat=2))
stab = {h: {g for g in G if zero(tensor(g, h))} for h in G}
for h, fix in stab.items():
    a = 8//gcd(*h, 8)
    assert fix == {g for g in G if g[0] % a == g[1] % a == 0}
assert Counter(map(len, stab.values())) == {1: 48, 4: 12, 16: 3, 64: 1}
involutions = [g for g in G if gcd(*g, 8) == 4]
assert len(involutions) == 3 and all(len(stab[g]) == 16 for g in involutions)
assert len(G)-sum(len(stab[g]) for g in involutions)-8 == 8
print("Difference stabilizers and the origin-independent union bound passed.")
