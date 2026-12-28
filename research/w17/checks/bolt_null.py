"""Null data at a rotating cut and seven-dimensional tail transport by direct Ricci."""
from itertools import product
import sympy as sp

u, v, x, z = sp.symbols("u v x z")
U, V = 0, 1
active = range(4)
coords = [u, v, x, z]
inds = range(7)
gamma = sp.diag(1/(1-x*x), 1-x*x)
q = sp.diag(v**2*gamma, 4, 9, 16)
B = (q.inv()*q.diff(v)/2).applyfunc(sp.cancel)
assert B.trace() == 2/v
assert sp.cancel(B.trace().diff(v)+(B*B).trace()) == 0
# A cut with fixed h at the tips. The scaled measurement radius L holds
# L^2/(R Y) = 2 (R/d) e_R/Y and R/d tends to J.
a, Y, J = sp.symbols("a Y J", positive=True)
R = sp.sqrt(a*a+a*Y/J)
assert sp.limit(R-a, a, sp.oo) == Y/(2*J)
assert sp.limit(R/(a/J), a, sp.oo) == J

b = sp.Matrix([x+z**2, 1-x*z, x+2*z, z-x**2, 1+x])
bs, bt = b[:2, :], b[2:, :]
I0 = sp.Matrix([[x, 1, z], [1, x+1, x*z], [z, x*z, -z]])
C0 = sp.Matrix([[1, x*z, 3], [z**2, -1, x]])
unit = sp.diag(4, 9, 16)
det0 = 1+x**2+z
der = lambda f, i: f.diff([x, z][i])
G = gamma.inv()


def tf(M):
    return M-gamma*(G*M).trace()/2


def conn(i, j, k):
    return sum(G[i, l]*(der(gamma[k, l], j)+der(gamma[j, l], k)
                        -der(gamma[j, k], l))/2 for l in range(2))


db = sp.Matrix(2, 2, lambda i, j: der(bs[j], i)-sum(
    conn(k, i, j)*bs[k] for k in range(2)))
sym = (db+db.T)/2
bst = (bs.T*G*bs)[0]
btt = (bt.T*unit.inv()*bt)[0]
i0 = (unit.inv()*I0).trace()
I = I0/v-bt*bt.T/(4*v**3)
C = C0-bt.jacobian([x, z]).T/(2*v)-bs*bt.T/(6*v**3)
E0 = v*tf(sp.Matrix([[1, x], [x, z]]))-tf(sym)/(2*v)-tf(bs*bs.T)/(8*v**3)
e = -(2+i0)*v+det0-((G*sym).trace()+btt/4)/v-bst/(6*v**3)
H = (E0+e*gamma/2).row_join(C).col_join(C.T.row_join(I))
assert sp.cancel((q.inv()*H).trace()+2/v-det0/v**2
                 +((G*sym).trace()+btt/2)/v**3+bst/(6*v**5)) == 0
# Nonzero second transverse metric derivatives and transverse beta and
# kappa derivatives must drop out of the tangential Ricci equations.
g = sp.zeros(7)
g[0, 1] = g[1, 0] = -1
g[1, 1] = 2*u*u*(x+v)
g[2:, 1] = u*b/v**2+u**2*sp.ones(5, 1)
g[1, 2:] = g[2:, 1].T
g[2:, 2:] = q+u*H+u*u*(sp.eye(5)+sp.ones(5, 5))
dg = [g.diff(coord) for coord in coords]
ddg = [[D.diff(coord) for coord in coords] for D in dg]


def at(v0, x0, z0):
    values = dict(zip(coords, map(sp.sympify, (0, v0, x0, z0))))
    def val(M):
        return M.xreplace(values)
    inv = val(g).inv()
    zero = sp.zeros(7)
    D = [val(M) for M in dg]+[zero]*3
    DD = [[val(M) for M in row]+[zero]*3 for row in ddg]+[[zero]*7]*3
    Dinv = [-inv*d*inv for d in D]
    def bracket(A, l, j, k):
        return A[j][l, k]+A[k][l, j]-A[l][j, k]
    gamma7 = {(i, j, k):sum(inv[i, l]*bracket(D, l, j, k)
                              for l in inds)/2 for i, j, k in product(inds, repeat=3)}
    def dconn(n, i, j, k):
        if n not in active:
            return 0
        return sum(Dinv[n][i, l]*bracket(D, l, j, k)+inv[i, l]*bracket(DD[n], l, j, k)
                   for l in inds)/2
    for j in range(1, 7):
        for k in range(j, 7):
            ric = sum(dconn(i, i, j, k)-dconn(k, i, j, i)
                      +sum(gamma7[i, i, l]*gamma7[l, j, k]
                           -gamma7[i, k, l]*gamma7[l, j, i] for l in inds)
                      for i in inds)
            assert ric == 0, (v0, x0, z0, j, k, ric)


for row in [(1, 0, 0), (3, "2/5", 2), (11, "-1/4", "-3/5")]:
    at(*row)
print("positive cut scaling, affine tail and 63 exact tangential Ricci tests passed")
