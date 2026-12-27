#!/usr/bin/env python3
"""Checks for Proposition 4 of papers/marked-moduli.pdf (catalog entry G08).  Needs numpy, about 30 seconds.

For all fourteen hypergeometric families the solutions of  D^4 f = z prod(D + alpha_j) f,  D = z d/dz,  are continued
numerically from z = 1/2.  No monodromy matrix is taken from the literature.  The invariant hermitian form h is found
from the loops around z = 0 and z = 1.  For five base points p per family a point q near the conifold point z = 1 is
found, on the sheet reached after n turns around z = 1, with h(Omega(q), Omega(p)) = 0.

T = 1 + N is the monodromy around z = 1.  With u = h(., Omega(p)) the condition reads  f(z)u + n f(z)Nu = 0.
Each zero is confirmed by the winding number on a circle around it.  Floating point, not interval arithmetic.
"""
import numpy as np
from math import comb, factorial
ST = {0: [1], 1: [0, 1], 2: [0, 1, 1], 3: [0, 1, 3, 1], 4: [0, 1, 7, 6, 1]}      # D^n = sum S(n,k) z^k d^k
FAM = {'X_5': (1/5, 2/5), 'X_8': (1/8, 3/8), 'X_{2,12}': (1/12, 5/12), 'X_{2,2,2,2}': (1/2, 1/2), 'X_{2,2,3}': (1/3, 1/2),
       'X_{2,4}': (1/4, 1/2), 'X_{2,6}': (1/6, 1/2), 'X_{3,4}': (1/4, 1/3), 'X_{4,6}': (1/6, 1/4), 'X_6': (1/6, 1/3),
       'X_10': (1/10, 3/10), 'X_{6,6}': (1/6, 1/6), 'X_{4,4}': (1/4, 1/4), 'X_{3,3}': (1/3, 1/3)}
BASE = [0.3+0.2j, 0.7-0.5j, -1.5+0.7j, 3+2j, 0.05+0.02j]
I = np.eye(4, dtype=complex)

def equation(a, b):
    c = np.poly([-a, -b, b-1, a-1])[::-1]; C = np.zeros((5, 6))
    for k in range(1, 5): C[k][k] += ST[4][k]
    for n in range(5):
        for k in range(n+1): C[k][k+1] -= c[n]*ST[n][k]
    return C

def step(C, c, Y, h, N=90):
    """Taylor step; rows of Y are the derivatives, columns the solutions"""
    sh = [[sum(C[k][m]*comb(m, j)*c**(m-j) for m in range(j, 6)) for j in range(6)] for k in range(5)]
    a = np.zeros((N+4, 4), complex)
    for k in range(4): a[k] = Y[k]/factorial(k)*h**k
    for n in range(N):
        s = 0
        for k in range(5):
            for j in range(6):
                i = n-j+k
                if n < j or i < 0 or sh[k][j] == 0 or (k == 4 and j == 0): continue
                ff = 1.
                for q in range(k): ff *= i-q
                s = s+sh[k][j]*ff*a[i]*h**(4+j-k)
        a[n+4] = -s/(sh[4][0]*(n+4)*(n+3)*(n+2)*(n+1))
    out = np.zeros((4, 4), complex)
    for k in range(4):
        w = np.array([np.prod([i-q for q in range(k)]) if k else 1. for i in range(N+4)])
        out[k] = (w[:, None]*a).sum(0)/h**k
    return out

def go(C, Y, pts):
    for p, q in zip(pts, pts[1:]):
        while abs(q-p) > 1e-15:
            R = 0.4*min(abs(p), abs(p-1)); d = q-p; h = d if abs(d) <= R else d/abs(d)*R
            Y = step(C, p, Y, h); p = p+h
    return Y

for name, (a, b) in FAM.items():
    C = equation(a, b); w = [np.exp(2j*np.pi*k/16) for k in range(17)]
    U, T = go(C, I, [x/2 for x in w]), go(C, I, [1-x/2 for x in w]); N = T-I
    assert np.abs(N@N).max() < 1e-8*np.abs(N).max()**2 and np.linalg.matrix_rank(N, tol=1e-7*np.abs(N).max()) == 1
    B = []
    for i in range(4):
        for j in range(i, 4):
            E = np.zeros((4, 4), complex); E[i, j] = E[j, i] = 1; B.append(E)
            if i != j: E = np.zeros((4, 4), complex); E[i, j], E[j, i] = 1j, -1j; B.append(E)
    A = np.array([np.concatenate([(M@E@M.conj().T-E).ravel() for M in (U, T)]) for E in B]).T
    _, s, vt = np.linalg.svd(np.vstack([A.real, A.imag])); assert s[-1] < 1e-9*s[-2]      # h is unique up to scale
    K = sum(x*E for x, E in zip(vt[-1], B)); K = K*np.sign(K[0, 0].real)
    assert sorted(np.sign(np.linalg.eigvalsh(K))) == [-1, -1, 1, 1]
    found = []
    for p in BASE:
        fp = go(C, I, [0.5+0j, p])[0]; u = K@fp.conj(); assert (fp@u).real > 0
        def FG(z):
            Y = go(C, I, [0.5+0j, z]); return Y[0]@u, Y[0]@N@u, Y[1]@u, Y[1]@N@u
        A0, B0, _, _ = FG(1-1e-5); c = -A0/B0*(-1e-5)                                   # n (z_n - 1) -> c
        for n in sorted((s*k for k in (10, 15, 20, 30, 40, 50, 70, 100, 150, 200, 300, 500, 1000, 3000) for s in (1, -1)), key=abs):
            if abs(c/n) > 0.7: continue
            z = 1+c/n; dz = 1
            for _ in range(30):
                g, gn, dg, dgn = FG(z); dz = -(g+n*gn)/(dg+n*dgn)
                if abs(dz) > 0.3*abs(z-1): dz *= 0.3*abs(z-1)/abs(dz)
                z += dz
                if abs(z-1) > 0.95 or abs(dz) < 1e-12*abs(z-1): break
            if abs(z-1) < 0.95 and abs(dz) < 1e-10*abs(z-1): break
        else: raise AssertionError((name, p))
        ring = [FG(z+0.1*abs(z-1)*np.exp(2j*np.pi*k/16)) for k in range(16)]; v = [g+n*gn for g, gn, _, _ in ring]
        wind = sum(np.angle(v[(k+1) % 16]/v[k]) for k in range(16))/(2*np.pi)
        g, gn, _, _ = FG(z); assert abs(wind-1) < 1e-9 and abs(g+n*gn) < 1e-8*min(map(abs, v))
        found.append(f'{n}: {z.real:.4f}{z.imag:+.4f}i')
    print(f'{name:12s} turns n: zero z_n  ', ' | '.join(found), flush=True)
print('all checks passed: a zero for each of the', len(FAM), 'families and each of the', len(BASE), 'base points')
