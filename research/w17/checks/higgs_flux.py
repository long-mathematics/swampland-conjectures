"""Doubled flux projection and the exterior decay powers."""
from fractions import Fraction
from sympy import Matrix, eye, zeros, Rational

for g, k in ((2, 1), (5, 1), (5, 3), (6, 5)):
    I = eye(g)
    O = zeros(g)
    S = O.row_join(-I).col_join(I.row_join(O))
    H = Matrix(g, g, lambda i, j: Rational(1, i+j+2))
    theta = Matrix(g, g, lambda i, j: Rational(i*j+2, i+j+3))
    T = I.row_join(O).col_join((-theta).row_join(I))
    G = T.T * Matrix.diag(H, H.inv()) * T
    J = -S*G
    assert J*J == -eye(2*g) and S*J == G
    W = eye(2*g)[:, g:g+k]
    kernel = W.row_join(J*W)
    P = eye(2*g)-kernel*(kernel.T*G*kernel).inv()*kernel.T*G
    assert P*P == P and P*J == J*P
    assert P.T*S == S*P and P*kernel == zeros(2*g, 2*k)
    assert P.T*G*(eye(2*g)-P) == zeros(2*g)
    survivors = eye(2*g)[:, k:]
    assert survivors.T*S*(eye(2*g)-P)*survivors == zeros(2*g-k)
    beta = survivors.T*S*(eye(2*g)-P)[:, :k]
    assert beta*(W.T*S) == survivors.T*S*(eye(2*g)-P)
    assert beta.rank() == k
    assert W.T*S*P == zeros(k, 2*g)
    if k == 1:
        assert any(z.q > 1 for z in P[:, 0])
# Norm on S_r of R_0, area of S_r, and residual times total gradient.
assert (Fraction(-5, 2)+1) == Fraction(-3, 2)
assert (Fraction(-1, 2)-1) == Fraction(-3, 2)
assert 3*(-1) == -3
print("doubled flux: mixed constitutive metrics, projection, broken rows and powers passed")
