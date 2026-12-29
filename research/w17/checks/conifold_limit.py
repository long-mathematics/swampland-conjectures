"""Exact projection and limiting filtration tests. No numerical period input."""
from sympy import Matrix, eye, zeros, Rational, I, expand

for g, k in ((2, 1), (3, 2), (5, 2)):
    n = g-k
    S = zeros(g).row_join(-eye(g)).col_join(eye(g).row_join(zeros(g)))
    W = eye(2*g)[:, g:g+k]
    X = Matrix(g, g, lambda i, j: Rational((i+2)*(j+2), i+j+3))
    Y = Matrix(g, g, lambda i, j: Rational(1, i+j+1)) + eye(g)
    T = Y[k:, k:].inv()*Y[k:, :k]
    V = -X[k:, :k] + X[k:, k:]*T
    Q = T.row_join(eye(n)).row_join(zeros(n, g)).col_join(
        V.row_join(zeros(n, g)).row_join(eye(n)))
    # Compare the explicit real map with the orthogonal projector even
    # after large changes to both purely broken blocks.
    for a, b in ((0, 0), (-19, 7), (199, 2**30)):
        B = Matrix.diag(eye(k), zeros(n))
        xt, yt = X + a*B, Y + b*B
        tri = eye(g).row_join(zeros(g)).col_join((-xt).row_join(eye(g)))
        G = tri.T * Matrix.diag(yt, yt.inv()) * tri
        J = -S*G
        K = W.row_join(J*W)
        P = eye(2*g)-K*(K.T*S*K).inv()*K.T*S
        assert P[k:g, :].col_join(P[g+k:, :]) == Q
    # Local inverse of the mixing map.
    assert Y[k:, k:]*T == Y[k:, :k] and X[k:, k:]*T - V == X[k:, :k]

# A rank-six linear model with one log and a holomorphic row which
# vanishes on the first cycle to first order. Use graph [I | tau].
S = zeros(3).row_join(eye(3)).col_join(-eye(3).row_join(zeros(3)))
def projection(t, logsize):
    tau = Matrix([[I*(1+logsize), 1+I/2+I*t, 1-2*I],
                  [1+I/2+I*t, -2*I-I*t*t/2, 1],
                  [1-2*I, 1, 3*I]])
    F = eye(3).row_join(tau)
    omega = F[1, :] + t*F[0, :]
    bar = omega.conjugate()
    def pair(x, y):
        return expand((x*S*y.T)[0])
    def primitive(x):
        return (x - pair(x, bar)/pair(omega, bar)*omega).expand()
    pivot = primitive(F[0, :])
    def kill(x):
        y = (x - x[0]/pivot[0]*pivot).applyfunc(lambda a: a.simplify())
        assert y[0] == 0
        return y
    left = kill(bar).col_join(kill(primitive(F[2, :])))
    full = left.col_join(left.conjugate())
    rows = full[:, 1:3].row_join(full[:, 4:6])
    return (rows.inv()*full[:, 3]).applyfunc(lambda a: a.simplify())

limit = projection(0, 0)
assert limit == projection(0, 100) and limit != zeros(4, 1)
for j in (5, 9, 16, 28):
    delta = projection(Rational(1, 2**j), j)-limit
    assert all(q.is_rational and abs(q) < 20*Rational(j+1, 2**j) for q in delta)
print("conifold limit: arbitrary broken blocks and logarithmic star elimination passed")
