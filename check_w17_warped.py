"""Identities used for torus-invariant W17 tubes with varying torus metric.

Needs SymPy. The analytic compactness argument is in papers/w17-capacity.tex
and is not certified by this script.
"""
import sympy as sp

x1, x2 = X = sp.symbols("x1 x2", real=True)
f = lambda n: sp.Function(n)(x1, x2)
zero = lambda z: sp.simplify(sp.expand(z)) == 0


def ricci(g, x):
    n, gi = len(x), sp.simplify(g.inv())
    d = sp.diff
    G = [[[sum(gi[i, l]*(d(g[l, j], x[m])+d(g[l, m], x[j])-d(g[j, m], x[l]))
               for l in range(n))/2 for m in range(n)] for j in range(n)] for i in range(n)]
    R = sp.Matrix(n, n, lambda j, m: sum(d(G[i][j][m], x[i])-d(G[i][j][i], x[m])
        + sum(G[i][i][l]*G[l][j][m]-G[i][m][l]*G[l][j][i] for l in range(n)) for i in range(n)))
    return G, R


def reduction():
    # g=e^{2w}(dx1^2+dx2^2)+G_ab(x)dy^a dy^b with a nondiagonal 2x2 block.
    w, A, u, a, b, c = map(f, ("w", "A", "u", "a", "b", "c"))
    y = sp.symbols("y1 y2")
    G2 = sp.Matrix([[a, b], [b, c]])
    gs = sp.exp(2*w)*sp.eye(2)
    g = sp.diag(gs, G2)
    Gam, Ric = ricci(g, list(X)+list(y))
    Gs, Rs = ricci(gs, X)
    kappa = -sp.exp(-2*w)*(sp.diff(w, x1, 2)+sp.diff(w, x2, 2))
    assert all(zero(z) for z in Rs-kappa*gs)
    F = u-A                                  # weight f in the note
    def hess(F, Gam, xs):
        return sp.Matrix(len(xs), len(xs), lambda i, j: sp.diff(F, xs[i], xs[j])
                         - sum(Gam[k][i][j]*sp.diff(F, xs[k]) for k in range(len(xs))))
    Ricf = Ric+hess(F, Gam, list(X)+list(y))
    ld = sp.log(a*c-b**2)
    psi = F-ld/2
    J = [G2.inv()*sp.diff(G2, x) for x in X]
    # Planar block: Ric_f = kappa g + Hess psi - tr(J_i J_j)/4.
    H = hess(psi, Gs, X)
    for i in range(2):
        for j in range(2):
            assert zero(Ricf[i, j]-kappa*gs[i, j]-H[i, j]+(J[i]*J[j]).trace()/4)
    assert all(zero(Ricf[i, 2+j]) for i in range(2) for j in range(2))
    # Torus block: G^{-1} Ric_f = -1/2 div_psi J.
    div = sp.exp(-2*w)*sum((sp.diff(J[i], X[i])-sp.diff(psi, X[i])*J[i] for i in range(2)), sp.zeros(2))
    assert all(zero(z) for z in G2.inv()*Ricf[2:, 2:]+div/2)
    # Weighted Laplacian of tr G minus tr(G div J) is tr(dG G^{-1} dG).
    tr = a+c
    L = sp.exp(-2*w)*sum(sp.diff(tr, x, 2)-sp.diff(psi, x)*sp.diff(tr, x) for x in X)
    P = sp.exp(-2*w)*sum((sp.diff(G2, x)*G2.inv()*sp.diff(G2, x)).trace() for x in X)
    assert zero(L-(G2*div).trace()-P)
    print("Reduced planar, mixed and torus equations passed for a general 2x2 block")


def planar():
    # Traceless Hessian in conformal coordinates and its divergence identity.
    w, v = f("w"), f("v")
    d = lambda F: (sp.diff(F, x1)-sp.I*sp.diff(F, x2))/2
    lhs = d(d(v))-2*d(w)*d(v)
    assert zero(lhs-sp.exp(2*w)*d(sp.exp(-2*w)*d(v)))
    v1, v2 = (sp.diff(v, x) for x in X)
    w1, w2 = (sp.diff(w, x) for x in X)
    h11 = sp.diff(v, x1, 2)-w1*v1+w2*v2
    h22 = sp.diff(v, x2, 2)+w1*v1-w2*v2
    h12 = sp.diff(v, x1, x2)-w2*v1-w1*v2
    e = sp.exp(-2*w)
    lap, k = e*(h11+h22), -e*(sp.diff(w, x1, 2)+sp.diff(w, x2, 2))
    full = e**2*(h11**2+2*h12**2+h22**2)
    V = [e*(h11*v1+h12*v2)-lap*v1, e*(h12*v1+h22*v2)-lap*v2]
    div = e*(sp.diff(V[0], x1)+sp.diff(V[1], x2))
    assert zero(div-(full-lap**2+k*e*(v1**2+v2**2)))
    print("Conformal Hessian equation and planar Bochner divergence passed")


def two_forms():
    # Q_ij=sum_k F_ik F_jk on the plane. Entries with k planar are pure trace,
    # so the traceless part involves only components with a torus or time leg.
    p, m = sp.symbols("p", real=True), sp.symbols("m0:6", real=True)
    F = sp.zeros(2, 5)
    F[0, 1], F[1, 0] = p, -p
    for r in range(3):
        F[0, 2+r], F[1, 2+r] = m[2*r], m[2*r+1]
    Q = F*F.T
    assert not (Q[0, 0]-Q[1, 1]).has(p) and not Q[0, 1].has(p)
    print("Traceless planar stress contains no pure planar flux")


def lattice():
    # Every nonzero vector of M in W24 has square at least 4/3, and every
    # nonzero vector of Lambda at least 2. Reuse the exact class enumeration.
    from check_w17_codimension_two import class_norms, e8
    from check_w24 import S
    class_norms("W24", [list(map(int, s)) for s in S], 4)
    assert min(sum(a*a for a in v) for v in e8(2) if any(v)) == 8


if __name__ == "__main__":
    reduction(); planar(); two_forms(); lattice()
