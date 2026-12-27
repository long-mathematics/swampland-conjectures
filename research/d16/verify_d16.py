#!/usr/bin/env python3
"""Checks for papers/finite-towers.pdf (catalog entry D16).  Needs sympy and mpmath.

Large complex structure (nilpotent) orbits of weight three with cubic form kappa.  Exact: monodromy
logarithms, weight filtrations of all faces, the space U of Lemma 3.  High precision: Hodge norms at
points with arbitrary hierarchies, the bound of Theorem 1, and the shortest charge of Theorem 2.
"""
import itertools, random
import sympy as sp
import mpmath as mp
mp.mp.dps = 60
random.seed(16)

MODELS = {                                      # kappa_ijk of the cubic form t^3 in nef generators
    'P(1,1,1,6,9)[18]': {(0, 0, 0): 9, (0, 0, 1): 3, (0, 1, 1): 1},
    'P(1,1,2,2,2)[8]': {(0, 0, 0): 8, (0, 0, 1): 4},
    'P2xP2[3,3]': {(0, 0, 1): 3, (0, 1, 1): 3},
    'P1xP1xP1 type (STU)': {(0, 1, 2): 1},
    'elliptic over F0': {(0, 0, 0): 8, (0, 0, 1): 2, (0, 0, 2): 2, (0, 1, 2): 1},
}


def setup(k):
    h = 1 + max(max(i) for i in k); kap = lambda *i: k.get(tuple(sorted(i)), 0); dim = 2*h + 2
    # basis: e0 | e_i | e^i | e^0 ; N_i e0 = e_i, N_i e_j = kappa_ijk e^k, N_i e^j = delta_ij e^0
    Ns = []
    for i in range(h):
        N = sp.zeros(dim)
        N[1+i, 0] = 1
        for j in range(h):
            for l in range(h): N[1+h+l, 1+j] = kap(i, j, l)
        N[dim-1, 1+h+i] = 1
        Ns.append(N)
    Q = sp.zeros(dim)                           # Q(e0,e^0) = -1, Q(e_i,e^i) = 1, antisymmetric
    Q[0, dim-1], Q[dim-1, 0] = -1, 1
    for i in range(h): Q[1+i, 1+h+i], Q[1+h+i, 1+i] = 1, -1
    for A, B in itertools.combinations(Ns, 2): assert A*B == B*A
    for A in Ns: assert (A.T*Q + Q*A) == sp.zeros(dim)
    return h, dim, Ns, Q


def span(vs, dim): return sp.Matrix.hstack(*vs) if vs else sp.zeros(dim, 0)
def meet(A, B):
    if A.cols == 0 or B.cols == 0: return sp.zeros(A.rows, 0)
    ker = sp.Matrix.hstack(A, -B).nullspace()
    return span((A*span([v[:A.cols, :] for v in ker], A.cols)).columnspace(), A.rows) if ker else sp.zeros(A.rows, 0)
def join(A, B): return span(sp.Matrix.hstack(A, B).columnspace(), A.rows)


def weights(N, n=3):
    """W_{n+m} = sum over a-b=m of ker N^{a+1} meet im N^b."""
    dim = N.rows; W = {}
    for m in range(-n, n+1):
        S = sp.zeros(dim, 0)
        for b in range(n+1):
            a = m + b
            if a < 0: continue
            S = join(S, meet(span((N**(a+1)).nullspace(), dim), span((N**b).columnspace(), dim)))
        W[n+m] = S
    return W


def norm_matrix(h, dim, Ns, Q, x, y):
    """Real symmetric matrix of the Hodge norm at z = x + i y."""
    I = mp.mpc(0, 1); Nm = [mp.matrix(N.tolist()) for N in Ns]; Qm = mp.matrix(Q.tolist())
    S = mp.matrix(dim); T = mp.matrix(dim)
    for i in range(h): S += (x[i] + I*y[i])*Nm[i]
    E = mp.eye(dim) + S + S*S/2 + S*S*S/6
    a0 = mp.matrix(dim, 1); a0[0] = 1
    Om = E*a0; F = [Om] + [Nm[i]*Om for i in range(h)]                   # F^3 and F^2
    cj = lambda v: v.apply(mp.conj)
    pair = lambda u, v: (u.T*Qm*v)[0]
    K = I*pair(Om, cj(Om)); K = mp.re(K)
    D = [F[1+i] - (pair(F[1+i], cj(Om))/pair(Om, cj(Om)))*Om for i in range(h)]
    G = mp.matrix(h)
    for i in range(h):
        for j in range(h): G[i, j] = -I*pair(D[i], cj(D[j]))
    sgn = 1 if K > 0 else -1; Ginv = (sgn*G)**-1
    H = mp.matrix(dim)
    a = Qm*Om
    H += 2*(a*cj(a).T).apply(mp.re)/(sgn*K)
    b = [Qm*d for d in D]
    for i in range(h):
        for j in range(h): H += 2*(Ginv[j, i]*(b[i]*cj(b[j]).T)).apply(mp.re)
    return H, sgn*K


def lll_min(H, basis):
    """Shortest vector up to a dimensional factor: exact Gram LLL started from the given basis."""
    n = H.rows; B = [list(v) for v in basis]
    ip = lambda u, v: sum(u[i]*H[i, j]*v[j] for i in range(n) for j in range(n) if u[i] and v[j])
    def gs():
        mu = mp.matrix(n); c = [mp.mpf(0)]*n
        G = [[ip(B[i], B[j]) for j in range(n)] for i in range(n)]; r = mp.matrix(n)
        for i in range(n):
            for j in range(i+1):
                r[i, j] = G[i][j] - sum(mu[j, l]*r[i, l] for l in range(j))
                if j < i: mu[i, j] = r[i, j]/c[j]
                else: c[i] = r[i, i]
        return mu, c
    k = 1; mu, c = gs()
    while k < n:
        for j in range(k-1, -1, -1):
            q = int(mp.nint(mu[k, j]))
            if q: B[k] = [s - q*t for s, t in zip(B[k], B[j])]; mu, c = gs()
        if c[k] >= (mp.mpf(3)/4 - mu[k, k-1]**2)*c[k-1]: k += 1
        else: B[k], B[k-1] = B[k-1], B[k]; mu, c = gs(); k = max(k-1, 1)
    best = min(ip(v, v) for v in B); lower = min(c)                       # min c_i bounds the minimum from below
    return best, lower


for name, k in MODELS.items():
    h, dim, Ns, Q = setup(k); a0 = sp.zeros(dim, 1); a0[0] = 1
    faces = [I for r in range(1, h+1) for I in itertools.combinations(range(h), r)]
    W, d = {}, {}
    for I in faces:
        N = sum((Ns[i] for i in I), sp.zeros(dim)); W[I] = weights(N)
        d[I] = max(j for j in range(4) if any(N**j*a0)) if any(a0) else 0
        inW = lambda m: W[I][m].cols > 0 and sp.Matrix.hstack(W[I][m], a0).rank() == W[I][m].rank()
        assert inW(3 + d[I]) and (d[I] == -3 or not inW(3 + d[I] - 1))     # eq. (top)
    U = sp.eye(dim)
    for N in Ns: U = meet(U, span(N.nullspace(), dim))
    for I in faces: U = meet(U, W[I][3 - d[I]])
    assert U.cols >= 1
    u = U[:, 0]; u = u*sp.ilcm(*[sp.fraction(c)[1] for c in u]); u = [mp.mpf(int(c)) for c in u]
    worst = mp.mpf(0); ratio = mp.mpf(0); Emin, Emax = mp.inf, mp.mpf(0)
    for trial in range(60):
        e = [random.choice([0, 1, 3, 8, 20])*random.random() for _ in range(h)]
        y = [mp.mpf(2)*mp.mpf(10)**mp.mpf(t) for t in e]; x = [mp.mpf(random.random()) for _ in range(h)]
        H, E = norm_matrix(h, dim, Ns, Q, x, y)
        order = sorted(range(h), key=lambda i: -y[i]); ys = [y[i] for i in order] + [mp.mpf(1)]
        dk = [d[tuple(sorted(order[:j+1]))] for j in range(h)]
        growth = mp.fprod((ys[j]/ys[j+1])**dk[j] for j in range(h))
        dist = sum(mp.sqrt(dk[j])*mp.log(ys[j]/ys[j+1]) for j in range(h))/2      # upper bound for d_B up to O(1)
        nu = mp.mpf(0); w = mp.matrix(u); nu = (w.T*H*w)[0]
        Emin, Emax = min(Emin, E/growth), max(Emax, E/growth)
        worst = max(worst, mp.sqrt(nu)*mp.exp(dist))
        # Theorem 2: adapted integral basis for this order against the true minimum
        pre = [tuple(sorted(order[:j+1])) for j in range(h)]; basis = []; have = sp.zeros(dim, 0); labels = []
        idx = sorted(itertools.product(range(7), repeat=h), key=sum)
        for l in idx:
            Ul = sp.eye(dim)
            for j in range(h): Ul = meet(Ul, W[pre[j]][l[j]])
            for c in range(Ul.cols):
                v = Ul[:, c]
                if sp.Matrix.hstack(have, v).rank() > have.cols:
                    have = sp.Matrix.hstack(have, v); basis.append(v*sp.ilcm(*[sp.fraction(t)[1] for t in v]))
        assert len(basis) == dim
        bv = [[int(t) for t in b] for b in basis]
        small = min(sum(b[i]*H[i, j]*b[j] for i in range(dim) for j in range(dim)) for b in bv)
        best, lower = lll_min(H, [[1 if i == j else 0 for j in range(dim)] for i in range(dim)])
        ratio = max(ratio, small/lower)
        if trial >= 14 and h == 3: break
    print(f"{name}: d_I = {[d[I] for I in faces]}, dim U = {U.cols}, E/growth in [{mp.nstr(Emin,3)}, {mp.nstr(Emax,3)}], "
          f"max |u| e^d = {mp.nstr(worst,4)}, max (list minimum / lattice minimum)^2 <= {mp.nstr(ratio,4)}")
    assert worst < 50 and ratio < 10**4
print('all checks passed')
