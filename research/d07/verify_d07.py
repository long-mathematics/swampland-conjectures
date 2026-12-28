#!/usr/bin/env python3
"""Checks for papers/tower-alignment.pdf (catalog entry D07).  Needs sympy and numpy, a few seconds.

1. d = 9: lengths of the BPS vectors, the thresholds 5 sqrt2/8, sqrt2/3, -1/(2 sqrt2) and the fractions of directions (exact).
2. d = 9: the closed geodesic of [[2,1],[1,1]]: mass formula, lower bound 2/sqrt5, duality after one turn (exact).
3. d = 9: numerical test of the classification for random geodesics with rational and irrational endpoints.
4. d = 4..8: weight polytopes of the particle charges, rates in the fundamental directions (exact).
5. d = 8, type II on T^2 with the same closed geodesic: string masses stay bounded below in string units.
6. d = 7: along geodesics to rational boundary points the 1/2 BPS mass is exactly exponential; convexity otherwise.
"""
import itertools, math, random
import numpy as np, sympy as sp
S, R = sp.sqrt, sp.Rational
rng = random.Random(7)

# ---- 1. thresholds in nine dimensions: x along the volume, unit metric dx^2 + ds_H^2/2
kk, sh, wi = 3/S(14), 1/S(2), S(R(8, 7)); need = 1/S(7)
assert sp.simplify(kk**2+sh**2-R(8, 7)) == 0 and wi**2 == R(8, 7)
c = 5*S(2)/8; s = S(1-c**2)
assert sp.simplify(kk*c-sh*s-need) == 0 and sp.simplify(s/c-S(7)/5) == 0          # irrational endpoint
c2 = -1/(2*S(2)); s2 = S(1-c2**2)
assert sp.simplify(kk*c2+sh*s2-need) == 0 and sp.simplify(-wi*c2-need) == 0         # rational endpoint and winding meet
c3 = S(2)/3; assert sp.simplify(kk*c3-need) == 0
f1, f2 = sp.simplify((c-c2)/2), sp.simplify((c3-c2)/2)
assert f1 == 7*S(2)/16 and f2 == 7*S(2)/24
print('1. thresholds cos = 5 sqrt2/8, sqrt2/3, -1/(2 sqrt2); fractions of directions', f1, '=', sp.N(f1, 5), ' and', f2, '=', sp.N(f2, 5))

# ---- 2. closed geodesic of A = [[2,1],[1,1]], fixed points phi and phi' of t -> (2t+1)/(t+1)
p, q, l = sp.symbols('p q l', real=True); phi, ph2 = (1+S(5))/2, (1-S(5))/2; E = sp.exp(l)
tau1 = (phi*E+ph2/E)/(E+1/E); tau2 = (phi-ph2)/(E+1/E)
form = ((p+q*tau1)**2+q**2*tau2**2)/tau2
assert sp.simplify(form-((p+q*phi)**2*E+(p+q*ph2)**2/E)/S(5)) == 0
assert sp.expand((p+q*phi)*(p+q*ph2)-(p**2+p*q-q**2)) == 0
L = 4*sp.log(phi); T = tau1+sp.I*tau2
v0 = complex(T.subs(l, 0.3)); v1 = complex(T.subs(l, 0.3+float(L)/1)); w = (2*v0+1)/(v0+1)
assert abs(w-v1) < 1e-12
print('2. |p+q tau|^2/tau_2 = ((p+q phi)^2 e^l + (p+q phi\')^2 e^-l)/sqrt5 >= 2/sqrt5; one turn has length 4 log phi =', sp.N(L, 6))

# ---- 3. random geodesics in d = 9
def rate(P, Q, xi, eta, c, u):                       # alpha_parallel of the KK charge (P,Q) at hyperbolic parameter u
    a, b = (P+Q*xi)**2, (P+Q*eta)**2; s = math.sqrt(1-c*c)
    return 3*c/math.sqrt(14)-s/math.sqrt(2)*(a*math.exp(u)-b*math.exp(-u))/(a*math.exp(u)+b*math.exp(-u))
need_f = 1/math.sqrt(7); bad = good = 0
for _ in range(4000):
    c = rng.uniform(-1, 1); eta = rng.uniform(-3, 3); rat = rng.random() < .5
    n, m = rng.randint(-5, 5), rng.randint(1, 5); g = math.gcd(n, m); n, m = n//g, m//g
    xi = n/m if rat else n/m+math.sqrt(2)/10
    if min(abs(c+1/math.sqrt(8)), abs(c-5*math.sqrt(2)/8)) < 1e-3: continue
    us = [k/2 for k in range(-24, 25)]
    cand = [(-n, m)] if rat else [(P, Q) for P in range(-12, 13) for Q in range(0, 9) if (P, Q) != (0, 0)]
    def lim(P, Q): return 3*c/math.sqrt(14)+(1 if rat and P*m+Q*n == 0 else -1)*math.sqrt(1-c*c)/math.sqrt(2)
    def ok(P, Q):
        r = [rate(P, Q, xi, eta, c, u) for u in us] if not rat else [lim(P, Q)]
        assert all(x >= y-1e-12 for x, y in zip(r, r[1:])) and r[-1] >= lim(P, Q)-1e-9
        return lim(P, Q) >= need_f
    aligned = -math.sqrt(8/7)*c >= need_f or any(ok(P, Q) for P, Q in cand)
    claim = rat or c <= -1/math.sqrt(8) or c >= 5*math.sqrt(2)/8
    assert aligned == claim; good += aligned; bad += not aligned
print('3. random geodesics in d = 9: classification confirmed,', good, 'aligned,', bad, 'not aligned')

# ---- 4. particle weights for E_n, n = 11-d, roots of length^2 = 2, nodes 1-3-4-5-6-7 and 2-4
print('4. squared rates in the fundamental directions')
for d in (8, 7, 6, 5, 4):
    n = 11-d; idx = {k: k-1 for k in range(1, n+1)}; A = 2*sp.eye(n)
    for a, b in [(1, 3), (2, 4)]+[(k, k+1) for k in range(3, n)]:
        if a in idx and b in idx: A[idx[a], idx[b]] = A[idx[b], idx[a]] = -1
    G = A.inv(); lam = sp.zeros(n, 1); lam[idx[n]] = 1
    if n == 3: lam[idx[2]] = 1                        # (3,2) of SL(3) x SL(2)
    assert (lam.T*G*lam)[0] == R(d-1, d-2)
    r = [((lam.T*G)[i])**2/G[i, i] for i in range(n)]
    allowed = {R(1, d-2)}|{R(1, d-2)+R(1, k) for k in range(1, n+1)}
    assert min(r) == r[idx[1]] == R(1, d-2) and set(r) <= allowed and r.count(R(1, d-2)) == 1
    assert G[0, 0] == R(4, d-2) and (lam.T*G)[0]**2/G[0, 0] == R(1, d-2)      # string charges: highest weight w_1, along H
    print('   d =', d, ':', ', '.join(f'node {i+1}: {r[i]}' for i in range(n)), ' minimum 1/(d-2)')

# ---- 5. type II on T^2, area 1, B = 0, shape on the closed geodesic: momenta (p,q), windings (r,t)
Lf = float(L); mn = 1e9
for u in np.linspace(0, Lf, 60, endpoint=False):
    t = complex(T.subs(l, u)); Gm = np.array([[1, t.real], [t.real, abs(t)**2]])/t.imag; Gi = np.linalg.inv(Gm)
    for v in itertools.product(range(-3, 4), repeat=4):
        if any(v): a, b = np.array(v[:2]), np.array(v[2:]); mn = min(mn, a@Gi@a+b@Gm@b)
assert abs(mn-2/math.sqrt(5)) < 2e-2 and mn >= 2/math.sqrt(5)-1e-12
print('5. T^2: smallest charge norm^2 on the closed geodesic', round(mn, 4), ' bound 2/sqrt5 =', round(2/math.sqrt(5), 4))

# ---- 6. d = 7: G = SL(5), particle charges in the 10 = Lambda^2, mass = |g^-1 q|
pairs = list(itertools.combinations(range(5), 2))
def wedge(M): return np.array([[M[i, k]*M[j, l]-M[i, l]*M[j, k] for (k, l) in pairs] for (i, j) in pairs])
for _ in range(200):
    B = np.eye(5)
    for _ in range(6):
        i, j = rng.sample(range(5), 2); e = np.eye(5); e[i, j] = rng.choice((-1, 1)); B = B@e
    pm = np.triu(np.array([[rng.gauss(0, .5) for _ in range(5)] for _ in range(5)]), 1)+np.diag([math.exp(rng.gauss(0, .3)) for _ in range(5)])
    h = np.sort(np.array([rng.gauss(0, 1) for _ in range(5)]))[::-1]; h -= h.mean(); h /= np.linalg.norm(h)
    W = wedge(B); e12 = np.zeros(10); e12[0] = 1; q = W@e12; assert np.allclose(q, np.round(q))
    f = lambda s, q: math.log(np.linalg.norm(wedge(np.diag(np.exp(-s*h)))@np.linalg.inv(wedge(pm))@np.linalg.inv(W)@q))
    v = [f(s, q) for s in (-3, -1, 0, 1, 2, 5)]; rt = h[0]+h[1]
    assert all(abs(a-v[2]+rt*s) < 1e-7 for a, s in zip(v, (-3, -1, 0, 1, 2, 5))) and rt >= 1/math.sqrt(5)-1e-12
    q2 = np.array([rng.randint(-4, 4) for _ in range(10)], float); q2[3] += 9
    y = [f(s, q2) for s in np.linspace(-4, 4, 33)]; assert all(y[i-1]+y[i+1]-2*y[i] > -1e-9 for i in range(1, 32))
print('6. SL(5): constant rate h1+h2 >= 1/sqrt5 for 200 random rational boundary points; log mass convex for random charges')
print('all checks passed')
