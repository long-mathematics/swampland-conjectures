#!/usr/bin/env python3
"""Period checks for Section 4 of papers/marked-moduli.pdf (catalog entry G08).  Needs mpmath, about one minute.

Mirror sextic, exponents 1/6, 1/3, 2/3, 5/6, conifold points psi^6 = 1.  Nothing is taken from the Sp(4, Z) matrices:
the four series at psi = 0 are continued with the Picard-Fuchs equation  psi^6 D^4 f = (D-1)(D-2)(D-4)(D-5) f,
D = psi d/dpsi.

1. The monodromies around psi = 1 and psi = -1 commute, the other pairs with psi = 1 do not (Proposition 3).
2. With base point psi = 0 the H^{3,0} coefficient a0 of Omega vanishes after two conifold loops (Proposition 4).
3. Near this zero the projection P_+ used in Lemma 2.9 of arXiv:1305.0231v6 leaves the period domain.
4. |i_phi alpha| / |alpha| = sqrt(3) c for phi = c sum dzbar_i d/dz_i and alpha = dz1 dz2 dz3 (Lemma 3.14 of 2602.13947v2).
5. The same kind of zero for the mirror quintic.
"""
from math import comb, factorial
from mpmath import mp, mpf, mpc, pi, expj, matrix, eye, findroot, fabs, sqrt, norm, nstr, lu_solve, conj, arg
mp.dps = 34
ST = {1: [0, 1], 2: [0, 1, 1], 3: [0, 1, 3, 1], 4: [0, 1, 7, 6, 1]}  # D^n = sum S(n,k) psi^k d^k
b0 = mpf('0.3')

class Family:
    """psi^m D^4 f = prod (D - e) f  for the exponents e in EX, conifold points psi^m = 1"""
    def __init__(self, m, EX):
        self.m, self.EX, self.AL = m, EX, [mpf(e)/m for e in EX]
        P = [1]
        for e in EX: P = [(P[i] if i < len(P) else 0)-e*(P[i-1] if i else 0) for i in range(len(P)+1)]
        self.L = m+5; C = [[0]*self.L for _ in range(5)]
        for k in range(1, 5): C[k][k+m] += ST[4][k]
        for n, c in ((4, P[0]), (3, P[1]), (2, P[2]), (1, P[3])):
            for k in range(1, n+1): C[k][k] -= c*ST[n][k]
        C[0][0] -= P[4]; self.C = C
        self.Y0 = self.series(b0); self.A0 = matrix(4, 4)
        for j in range(4):
            for k in range(4): self.A0[k, j] = self.Y0[j][k]

    def step(self, c, y, h, N=115):
        """Taylor step for (f, f', f'', f''') from c to c+h"""
        C, L = self.C, self.L
        sh = [[sum(C[k][l]*comb(l, j)*c**(l-j) for l in range(j, L) if C[k][l]) for j in range(L)] for k in range(5)]
        a = [y[k]/factorial(k) for k in range(4)]
        for n in range(N):
            s = mpc(0)
            for k in range(5):
                for j in range(L):
                    i = n-j+k
                    if n < j or i < 0 or sh[k][j] == 0 or (k == 4 and j == 0): continue
                    ff = 1
                    for q in range(k): ff *= i-q
                    s += sh[k][j]*ff*a[i]
            a.append(-s/(sh[4][0]*(n+4)*(n+3)*(n+2)*(n+1)))
        return [sum(a[i]*(factorial(i)//factorial(i-k))*h**(i-k) for i in range(k, len(a))) for k in range(4)]

    def series(self, psi):
        """the solutions psi^e (1 + ...) and three derivatives, |psi| < 1"""
        out = []
        for a, e0 in zip(self.AL, self.EX):
            c = mpf(1); v = [mpc(0)]*4; n = 0
            while True:
                e = e0+self.m*n; t = c*psi**e; ff = mpf(1)
                for k in range(4): v[k] += t*ff/psi**k; ff *= e-k
                if fabs(t) < mpf(10)**(-mp.dps-6): break
                for b in self.AL: c *= (a+n)/(a-b+n+1)
                n += 1
            out.append(v)
        return out

    def loop(self, j):
        """arc |psi| = 0.3, straight line towards the j-th conifold point, positive circle around it, and back"""
        w = expj(2*pi*j/self.m); arc = [b0*expj(2*pi*j/(4*self.m)*k) for k in range(5)] if j else [mpc(b0)]
        mid = [mpf('0.45')*w, mpf('0.56')*w, mpf('0.65')*w]
        return arc + mid + [w-mpf('0.35')*w*expj(2*pi*k/12) for k in range(1, 12)] + mid[::-1] + arc[::-1]

    def go(self, Y, pts):
        for p, q in zip(pts, pts[1:]):
            if fabs(q-p) > mpf(10)**-20: Y = [self.step(p, y, q-p) for y in Y]
        return Y

    def mono(self, j):                                           # f -> f M along the loop
        Y = self.go(self.Y0, self.loop(j)); B = matrix(4, 4)
        for i in range(4):
            for k in range(4): B[k, i] = Y[i][k]
        return self.A0**-1*B

def winding(f, z, rad=mpf('0.02'), n=48):
    v = [f(z+rad*expj(2*pi*k/n)) for k in range(n)]
    return sum(arg(v[(k+1) % n]/v[k]) for k in range(n))/(2*pi)

X6 = Family(6, (1, 2, 4, 5)); AL, Y0, series, loop, go, mono = X6.AL, X6.Y0, X6.series, X6.loop, X6.go, X6.mono
M = {0: mono(0)}
Rm = matrix(4, 4)
for i in range(4): Rm[i, i] = expj(2*pi*AL[i])                   # psi -> exp(2 pi i/6) psi
for j in range(1, 6): M[j] = Rm**(-j)*M[0]*Rm**j
if norm(M[2]-mono(2)) > norm(M[2])*mpf(10)**-20: M = {0: M[0], **{j: Rm**j*M[0]*Rm**(-j) for j in range(1, 6)}}
assert norm(M[2]-mono(2)) < norm(M[2])*mpf(10)**-20
I = eye(4)
assert norm((M[0]-I)*(M[0]-I)) < mpf(10)**-20 and norm(M[0]-I) > 1      # unipotent of rank one
dev = {j: norm(M[0]*M[j]*M[0]**-1*M[j]**-1-I) for j in range(1, 6)}
print('1. |[T_0, T_j] - 1| for psi_j = exp(2 pi i j/6):', ', '.join(f'j={j}: {nstr(dev[j], 3)}' for j in dev))
assert dev[3] < mpf(10)**-20 and min(dev[j] for j in (1, 2, 4, 5)) > 1000

# invariant forms in the basis of solutions: hermitian K (diagonal) with M K M^* = K, symplectic Q with M Q M^T = Q
rows = []; rhs = []
for m in (M[0], M[1]):
    for i in range(4):
        for j in range(4):
            c = [m[i, l]*conj(m[j, l]) - (1 if i == j == l else 0) for l in range(4)]
            rows += [[x.real for x in c[1:]], [x.imag for x in c[1:]]]; rhs += [-c[0].real, -c[0].imag]
K = [mpf(1)] + list(lu_solve(matrix(rows), matrix(rhs)))
KM = matrix(4, 4)
for i in range(4): KM[i, i] = K[i]
assert max(norm(m*KM*m.H-KM)/norm(m)**2 for m in M.values()) < mpf(10)**-18
print('   invariant hermitian form, diagonal', ', '.join(nstr(x, 6) for x in K), ' signature (2,2)')
assert K[0] > 0 > K[1] and K[2] > 0 > K[3]
r = M[0]-I                                                        # rank one: r = x y^T,  M Q M^T = Q fixes Q14 : Q23
def q_defect(t):
    Q = matrix(4, 4); Q[0, 3], Q[3, 0], Q[1, 2], Q[2, 1] = 1, -1, t, -t
    return M[0]*Q*M[0].T-Q
d0, d1 = q_defect(mpf(0)), q_defect(mpf(1)); t = -d0[0, 1]/(d1[0, 1]-d0[0, 1])
assert norm(q_defect(t)) < mpf(10)**-18

# ---- 2. zero of a0 on the sheet reached by the loop around psi_2 followed by the loop around psi_0
W = M[0]*M[2]
def sheet(psi, W, k=0): S = series(psi); return [sum(S[l][k]*W[l, j] for l in range(4)) for j in range(4)]
z = findroot(lambda p: sheet(p, W)[0], mpc('0.2167', '-0.0007'))
Om = sheet(z, W); size = sqrt(sum(fabs(K[j])*fabs(Om[j])**2 for j in range(4)))
nz = lambda v: sum(K[j]*fabs(v[j])**2 for j in range(4))
print('2. a0 = 0 at psi =', nstr(z, 16), ' |a0|/|Omega| =', nstr(fabs(Om[0])/size, 3))
assert fabs(Om[0])/size < mpf(10)**-22 and fabs(Om[1])*sqrt(-K[1])/size > mpf('0.01')
direct = go(Y0, loop(2)+loop(0)[1:]+[mpc('0.26'), z])
assert fabs(direct[0][0])/size < mpf(10)**-18
print('   same zero by continuing the equation along the whole path, relative size', nstr(fabs(direct[0][0])/size, 3))
base = nz(sheet(z, I)); assert base > 0 and fabs(nz(Om)/base-1) < mpf(10)**-18
print('   <Omega, Omega> > 0 and unchanged by the continuation')
wind = winding(lambda p: sheet(p, W)[0], z)
print('   winding number of a0 on |psi - psi*| = 0.02:', nstr(wind, 6)); assert fabs(wind-1) < mpf(10)**-15

# ---- 3. projection exp . p_+ . log : drop the (-2,2) part of the logarithm
def in_D(v, w):
    h = lambda x, y: sum(K[j]*x[j]*conj(y[j]) for j in range(4))
    return h(v, v).real > 0 and (h(v, v)*h(w, w)-h(v, w)*h(w, v)).real < 0
def test(psi, W):
    v, w = sheet(psi, W), sheet(psi, W, 1)
    v = [x/v[0] for x in v]; w = [x-w[0]*y for x, y in zip(w, v)]; w = [x/w[1] for x in w]
    # third column from the symplectic condition; columns of g span F^3, F^2, F^1
    Qi = lambda x, y: (x[0]*y[3]-x[3]*y[0]) + (x[1]*y[2]-x[2]*y[1])*t
    f = -t*v[1]; g = matrix([[1, 0, 0, 0], [v[1], 1, 0, 0], [v[2], w[2], 1, 0], [v[3], w[3], f, 1]])
    assert fabs(Qi(v, w)) < mpf(10)**-15*(1+max(map(fabs, v))*max(map(fabs, w)))
    N = g-I; X = N-N*N/2+N*N*N/3; X[2, 0] = 0; X[3, 1] = 0
    G = I+X+X*X/2+X*X*X/6
    return in_D(v, w), in_D([G[i, 0] for i in range(4)], [G[i, 1] for i in range(4)])
near = [test(z+mpf(s)*expj(a), W) for s in ('0.1', '0.01', '0.001') for a in (0, 1.5, 3, 4.5)]
assert all(x and not y for x, y in near)
assert all(test(mpf(s)*expj(mpf(a)/3), I) == (True, True) for s in ('0.2', '0.5', '0.8') for a in range(19))
print('3. twelve points near psi*: period point in D, projected point not in D; on the first sheet both are in D')

# the exact example in the paper: F^3 = (1,1,1,0), F^2 = F^3 + (0,1,0,s), h = diag(1,-1,1,-1), Q = e0^e3 + s e1^e2
for s in (1, -1):
    g = matrix([[1, 0, 0, 0], [1, 1, 0, 0], [1, 0, 1, 0], [0, s, -s, 1]]); H = [1, -1, 1, -1]
    Q = matrix([[0, 0, 0, 1], [0, 0, s, 0], [0, -s, 0, 0], [-1, 0, 0, 0]])
    G2 = [[sum(H[k]*g[k, i]*g[k, j] for k in range(4)) for j in (0, 1)] for i in (0, 1)]
    assert norm(g.T*Q*g-Q) == 0 and G2[0][0] == 1 and G2[0][0]*G2[1][1]-G2[0][1]**2 == -3
    N = g-I; X = N-N*N/2+N*N*N/3; X[2, 0] = 0; X[3, 1] = 0; G = I+X+X*X/2+X*X*X/6
    assert G[0, 0] == G[1, 0] == 1 and G[2, 0] == 0 and sum(H[k]*G[k, 0]**2 for k in range(4)) <= 0
print('   exact example with F^3 = (1,1,1,0): in D, projection not in D')

# ---- 4. contraction on (3,0)-forms at a point
c = mpf('0.6'); val = {}
for i in range(3): val[tuple(('zb' if l == i else 'z', l) for l in range(3))] = c
ratio = sqrt(sum(x*x for x in val.values())); assert fabs(ratio-sqrt(3)*c) < mpf(10)**-30 and ratio > 1 > c
print('4. |phi| = 0.6 on tangent vectors, |i_phi alpha|/|alpha| =', nstr(ratio, 5), 'on (3,0)-forms')

# ---- 5. mirror quintic, base point psi = 0: negative loop around psi_1, then positive loop around psi_0
X5 = Family(5, (1, 2, 3, 4)); W = X5.mono(0)*X5.mono(1)**-1
a0 = lambda p: sum(f[0]*W[l, 0] for l, f in enumerate(X5.series(p)))
z = findroot(a0, mpc('0.36475', '-0.08714')); wind = winding(a0, z)
d = X5.go(X5.Y0, X5.loop(1)[::-1]+X5.loop(0)[1:]+[z])
assert fabs(a0(z)) < mpf(10)**-25 and fabs(wind-1) < mpf(10)**-15 and fabs(d[0][0]) < mpf(10)**-20 and fabs(d[1][0]) > 1
print('5. quintic: a0 = 0 at psi =', nstr(z, 16), ' winding number', nstr(wind, 6))
print('all checks passed')
