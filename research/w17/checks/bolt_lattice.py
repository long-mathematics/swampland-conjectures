"""Exact stationary character test at the smooth order-seven K3 period."""
from itertools import product

import sympy as sp

p = 7
A = -sp.Matrix([[0, p, 0, 0], [p, 0, 0, 0],
                [0, 0, 4, 1], [0, 0, 1, 2]])
l = sp.Matrix([1, -1, 1, 0])
t = sp.Matrix([0, 0, 0, -1])


def dot(x, y):
    return (x.T*A*y)[0]


m = dot(l, l)/2
assert (m, dot(l, t), dot(t, t), A.det()) == (5, 1, -2, -p**3)
basis = [v*sp.ilcm(*(z.q for z in v)) for v in (l.T*A).nullspace()]
P = sp.Matrix.hstack(*basis)
assert all(u.q == 1 for u in P)
assert P.rank() == 3 and (P.T*A*P).is_negative_definite
U = sp.Matrix([[0, 1], [1, 0]])
gram = sp.diag(A, U)


def T(b):
    mat = sp.eye(6)
    mat[:4, 5] = b
    mat[4, :4] = -b.T*A
    mat[4, 5] = -dot(b, b)/2
    return mat


S = sp.diag(sp.eye(4), -U)
F = T(-t)*S*T(l)
for M in (S, T(l), T(-t), F):
    assert M.T*gram*M == gram and all(z.q == 1 for z in M)
    assert abs(M.det()) == 1
    E = sp.diag(A.inv(), sp.eye(2))
    assert all(z.q == 1 for z in E.inv()*M*E)
s0 = l/(2*m)-t
assert dot(s0, l) == 0
line = sp.Matrix([0, 0, 0, 0, -m, 1])
new = sp.Matrix([0, 0, 0, 0, -1/(4*m), 1])
assert F*line == 2*m*T(s0)*new
for x in basis:
    coord = x.col_join(sp.zeros(2, 1))
    assert F*coord == T(s0)*coord
assert F*l.col_join(sp.zeros(2, 1)) == (l-2*m*t).col_join(sp.Matrix([11, 10]))
print("K3 period, lattice isometries and dual Wilson plane passed")

# Covering basis used for momenta and windings. Last coordinate is the singlet.
rows = []
for basis_change, N, s, g_power in (
        (sp.Matrix([[0, -1], [1, 0]]), p, 0, -1),
        (sp.Matrix([[1, 1], [-1, 1]]), 2*p, 1, 1)):
    assert basis_change.det()*p == N
    assert basis_change.T*basis_change == basis_change.det()*sp.eye(2)
    assert basis_change*sp.Matrix([s, 1])/N == sp.Matrix([sp.Rational(g_power, p), 0])
    n = basis_change.T[0, :]
    w = basis_change.inv()[0, :]
    assert all(z.q == 1 for z in N*w*sp.diag(1/sp.Integer(p), 1))
    B = sp.diag(basis_change.T, basis_change.inv())
    ip = sp.kronecker_product(U, sp.eye(2))
    assert B.T*ip*B == ip
    for b in [sp.zeros(4, 1)]+[N*sign*v for v, sign in product(basis, [-1, 1])]:
        row = (-b.T*A).row_join(n).row_join(-dot(b, b)/2*w).row_join(sp.zeros(1, 1))
        rows.append(row)
        # Difference from using Lambda in the north chart. Coefficients of
        # dual coordinates and of the covering fractional winding are integral.
        for J in (3, 5, 7, 49):
            for v in basis:
                mx = N*v
                b1 = b+J*mx
                delta = (-(b1-b).T*A*A.inv()).row_join(
                    -(dot(b1, b1)-dot(b, b))/2*w*sp.diag(1/sp.Integer(p), 1))/J
                assert all(z.q == 1 for z in delta)
R = sp.Matrix.vstack(*rows)
line1 = l.col_join(sp.zeros(5, 1))
singlet = sp.eye(9)[:, 8]
assert R.rank() == 7 and R*line1 == R*singlet == sp.zeros(R.rows, 1)
proj = sp.eye(9)[[0, 1, 2, 3, 5, 7], :]
row_new = (F*proj)[4, :]
assert (row_new*line1)[0] == 11
extended = R.col_join(row_new)
assert extended.rank() == 8 and extended.nullspace() == [singlet]
print("two circle bases, patch shifts, common ranks 7 and 8 passed")

# Invariant K3 form pairing and composition of the classical reduced potentials.
x = sp.Matrix(sp.symbols("x:4"))
b = sp.Matrix(sp.symbols("b:4"))
sigma = sp.Matrix(sp.symbols("s:4"))
a = sp.Matrix(sp.symbols("a:4"))
D, B0, n0, k = sp.symbols("D B n k")
Ax = a+B0*sigma
Aw = D-dot(sigma, Ax)/2
Ax1 = a+B0*(sigma+b)
Aw1 = D-dot(b, a)/2-dot(sigma+b, Ax1)/2
assert sp.expand(Aw1-Aw+dot(b, Ax)+dot(b, b)*B0/2) == 0
q = T(b)*x.col_join(sp.Matrix([n0, k]))
assert sp.expand(n0*B0-dot(x, Ax1)+k*Aw1
                 -q[4]*B0+dot(q[:4, :], Ax)-q[5]*Aw) == 0
print("classical Page potential and spectral flow agree")
# Fourier transform the twined RR ground-state counts. The prime-order
# geometric action has three fixed points for every nonidentity power.
assert (24+(p-1)*3) == 6*p and (24-3) == 3*p
assert sum([6]+[3]*(p-1)) == 24
print("free singlet multiplicities by residue", [6]+[3]*(p-1))
