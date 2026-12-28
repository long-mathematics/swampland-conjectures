#!/usr/bin/env python3
"""Checks for papers/brane-distance.tex (catalog row D08).

Kaehler cones below are simplicial with the listed nef generators, so the
extremal curve classes are the dual basis.  Volumes are normalised to be equal.
Exact parts use sympy, sampling parts use floating point quadrature.
"""
import itertools, math, random
import sympy as sp

random.seed(20261228)

# ---------------------------------------------------------------- geometries
def cubic(entries, n):
    k = {}
    for idx, val in entries.items():
        for p in set(itertools.permutations(idx)):
            k[p] = val
    return n, k

GEOM = {
    'bicubic P2xP2(3,3)':        cubic({(0,0,1):3,(0,1,1):3}, 2),
    'P(1,1,1,6,9)[18]':          cubic({(0,0,1):1,(0,1,1):3,(1,1,1):9}, 2),
    'P1xP3(2,4)':                cubic({(0,1,1):4,(1,1,1):2}, 2),
    'P1xP1xP2(2,2,3)':           cubic({(0,1,2):3,(0,2,2):2,(1,2,2):2}, 3),
    'tetraquadric':              cubic({(0,1,2):2,(0,1,3):2,(0,2,3):2,(1,2,3):2}, 4),
    'Enriques CY, 3-dim. slice': cubic({(0,1,2):2}, 3),
    # pullbacks of H-E1, H-E2, H from dP2 and S = section + c_1(B)
    'elliptic over dP2':         cubic({(0,1,3):1,(0,2,3):1,(1,2,3):1,(2,2,3):1,
                                        (0,3,3):2,(1,3,3):2,(2,3,3):3,(3,3,3):7}, 4),
}

def tri(g, a, b, c):
    n, k = g
    return sum(v*a[i]*b[j]*c[l] for (i,j,l), v in k.items())

# ---------------------------------------------------------------- 1. identity
def identity():
    f0, f1, f2 = sp.symbols('f0 f1 f2', positive=True)   # t^3, t^2 P, t P^2
    c = f1/f0
    a = c
    b = 2*(c - f2/f1)
    v2 = 3*(c**2 - f2/f0)
    assert sp.simplify(a*b - sp.Rational(2,3)*v2) == 0
    # |v|^2 = -3 t v0^2/t^3 with v0 = P - c t
    tv2 = f2 - 2*c*f1 + c**2*f0
    assert sp.simplify(-3*tv2/f0 - v2) == 0
    print('1. identity  a*b = (2/3)|v|^2 : exact')

# ---------------------------------------------------------------- 2. two points
GL = None
def gauss(n=40):
    global GL
    if GL is None:
        import numpy as np
        x, w = np.polynomial.legendre.leggauss(n)
        GL = [((xi+1)/2, wi/2) for xi, wi in zip(x, w)]
    return GL

def straight_length(g, t, P, S):
    """length of t+sP, 0<=s<=S; substitution s = S*(e^{Lu}-1)/(e^L-1)."""
    f0, f1, f2, f3 = tri(g,t,t,t), tri(g,t,t,P), tri(g,t,P,P), tri(g,P,P,P)
    L = math.log(1+S*max(f1/f0, 1e-12)*10) + 1e-9
    tot, m = 0.0, 24
    for j in range(m):
        for x, w in gauss():
            u = (j+x)/m
            s = S*math.expm1(L*u)/math.expm1(L)
            ds = S*L*math.exp(L*u)/math.expm1(L)
            F  = f0+3*s*f1+3*s*s*f2+s**3*f3
            tP = f1+2*s*f2+s*s*f3
            PP = f2+s*f3
            c = tP/F
            tot += w/m*ds*math.sqrt(max(0.0, 3*(c*c-PP/F)))
    return tot

def two_points(N=1500):
    print('2. two-point theorem, %d random pairs per geometry' % N)
    for name, g in GEOM.items():
        n = g[0]
        worst_prod = worst_A = worst_max = 1e9
        for _ in range(N):
            spread = random.choice([0.05, 0.5, 3, 8])
            base = [random.uniform(-3,3) for _ in range(n)]
            t0 = [math.exp(x) for x in base]
            t1 = [math.exp(x+random.uniform(-spread,spread)) for x in base]
            r = (tri(g,t0,t0,t0)/tri(g,t1,t1,t1))**(1/3)
            t1 = [r*x for x in t1]
            eps = min(b/a for a, b in zip(t0, t1))
            if eps > 1-1e-3: continue
            A = -math.log(eps)
            P = [max(0.0, b-eps*a) for a, b in zip(t0, t1)]
            BP = math.log(tri(g,t0,t0,P)/tri(g,t1,t1,P))
            L = straight_length(g, t0, P, 1/eps)
            worst_prod = min(worst_prod, A*BP/L**2)
            worst_A = min(worst_A, A/L)
            worst_max = min(worst_max, max(A, BP)/L)
        assert worst_prod >= 2/3-1e-6 and worst_A >= 1/math.sqrt(3)-1e-6
        assert worst_max >= math.sqrt(2/3)-1e-6
        print('   %-27s min A*B/L^2 = %.6f  min A/L = %.4f  min max(A,B)/L = %.4f'
              % (name, worst_prod, worst_A, worst_max))
    print('   bounds                      2/3 = 0.666667      1/sqrt3 = %.4f         sqrt(2/3) = %.4f'
          % (1/math.sqrt(3), math.sqrt(2/3)))

# ---------------------------------------------------------------- 3. bicubic
def bicubic():
    x, y = 1, 1+sp.sqrt(3)
    g = GEOM['bicubic P2xP2(3,3)']
    t, H1, H2 = [x,y], [1,0], [0,1]
    res = []
    for H in (H1, H2):
        c = tri(g,t,t,H)/tri(g,t,t,t)
        v2 = 3*(c**2-tri(g,t,H,H)/tri(g,t,t,t))
        b = 2*(c-tri(g,t,H,H)/tri(g,t,t,H))
        res.append((sp.nsimplify(sp.radsimp(sp.simplify(c**2/v2))),
                    sp.nsimplify(sp.radsimp(sp.simplify(b**2/v2)))))
    assert res[0] == (sp.Rational(2,3), sp.Rational(2,3))
    print('3. bicubic at t = H1+(1+sqrt3)H2: squared rates towards H1, curves %s, divisors %s'
          % res[0])
    print('   towards H2: curves %.4f, divisors %.4f' % tuple(float(z) for z in res[1]))
    # best rate in the weaker direction, scanned along the whole moduli space
    lo = 9
    for k in range(-4000, 4001):
        r = math.exp(k/400)
        t = [1.0, r]
        for H in (H1, H2):
            c = tri(g,t,t,H)/tri(g,t,t,t)
            v = math.sqrt(3*(c*c-tri(g,t,H,H)/tri(g,t,t,t)))
            b = 2*(c-tri(g,t,H,H)/tri(g,t,t,H))
            lo = min(lo, max(c, b)/v)
    assert abs(lo-math.sqrt(2/3)) < 1e-5
    print('   minimum over the moduli space of the best rate: %.6f' % lo)

# ---------------------------------------------------------------- 4. asymptotics
def log_path(g, xi):
    """length of sum_i exp(s xi_i) D_i, 0<=s<=1, after normalising the volume"""
    n, k = g
    mono = {}
    for (i,j,l), v in k.items():
        e = [0]*n; e[i]+=1; e[j]+=1; e[l]+=1
        mono[tuple(e)] = mono.get(tuple(e), 0)+v
    M = [(sum(a*b for a, b in zip(e, xi)), sum(a*b*b for a, b in zip(e, xi)), math.log(v))
         for e, v in mono.items()]
    tot, m = 0.0, 200
    for j in range(m):
        for x, w in gauss():
            s = ((j+x)/m)**2; ds = 2*(j+x)/m     # refine near s=0
            lw = [s*p+lv for p, q, lv in M]
            top = max(lw)
            ww = [math.exp(z-top) for z in lw]
            W = sum(ww)
            m1 = sum(z*p for z, (p,q,lv) in zip(ww, M))/W
            m2 = sum(z*p*p for z, (p,q,lv) in zip(ww, M))/W
            q1 = sum(z*q for z, (p,q,lv) in zip(ww, M))/W
            G = q1-(m2-m1*m1)-m1*m1/3
            tot += w/m*ds*math.sqrt(max(0.0, G/2))
    return tot

def numdim(g, idx):
    v = [1 if i in idx else 0 for i in range(g[0])]
    if tri(g, v, v, v): return 3
    return 2 if any(tri(g, v, v, [int(i==j) for i in range(g[0])]) for j in range(g[0])) else 1

def asymptotics():
    print('4. sectors: max(A_q,B_L) - (length of explicit path) for scales 10, 20, 40, 80')
    for name, g in GEOM.items():
        n = g[0]
        worst = {}
        worst3 = {}
        for perm in itertools.permutations(range(n)):
            for _ in range(6 if n < 4 else 2):
                xs = sorted((random.uniform(-1, 1) for _ in range(n)), reverse=True)
                # random degenerate patterns to test equal scalings
                if random.random() < .3 and n > 2: xs[1] = xs[0]
                for lam in (10, 20, 40, 80):
                    xi = [0]*n
                    for a, i in enumerate(perm): xi[i] = lam*xs[a]
                    kk = next(j for j in range(1, n+1) if numdim(g, perm[:j]) == 3)
                    if kk == 1: continue
                    # volume normalisation (log)
                    lv = max(xi[i]+xi[j]+xi[l] for (i,j,l) in g[1])
                    xi = [z-lv/3 for z in xi]
                    N = [int(i in perm[:kk-1]) for i in range(n)]
                    e = lambda i: [int(i == j) for j in range(n)]
                    if numdim(g, perm[:kk-1]) == 2: q = [tri(g, N, N, e(i)) for i in range(n)]
                    else: q = [tri(g, e(perm[0]), e(perm[1]), e(i)) for i in range(n)]
                    lvol = lambda z: z    # O(1) volume factors are part of K
                    A = -max(xi[i] for i in range(n) if q[i])
                    best = A
                    if numdim(g, perm[:1]) == 1:
                        L = e(perm[0])
                        best = max(best, -max(xi[i]+xi[j] for i in range(n) for j in range(n)
                                              if tri(g, L, e(i), e(j))))
                    d = log_path(g, xi)
                    worst[lam] = min(worst.get(lam, 9e9), best-d)
                    worst3[lam] = min(worst3.get(lam, 9e9), A-d/math.sqrt(3))
        if worst:
            print('   %-27s' % name, ' '.join('%8.4f' % worst[l] for l in (10,20,40,80)),
                  '  | A - L/sqrt3:', ' '.join('%8.4f' % worst3[l] for l in (10,20,40,80)))
            assert worst[80] > worst[20]-0.3 and worst3[80] > worst3[20]-0.3

# ---------------------------------------------------------------- 5. Enriques
def enriques():
    s = sp.symbols('s', real=True)
    x, y1, y2 = sp.exp(s), sp.Integer(1), sp.exp(-s)
    # t^3 = 6 x y^2, y^2 = 2 y1 y2; metric 3 drho^2 + (hyperbolic), rho = log(y^2)/2
    rho = sp.log(2*y1*y2)/2
    ang = sp.log(y1/y2)/2                      # rapidity in the plane <f1,f2>
    speed2 = sp.simplify(3*sp.diff(rho, s)**2+sp.diff(ang, s)**2)
    assert speed2 == 1 and sp.simplify(x*y1*y2) == 1
    # independent check of the metric from the cubic
    X, Y1, Y2 = sp.symbols('X Y1 Y2', positive=True)
    H = -sp.hessian(sp.log(X*Y1*Y2), (X, Y1, Y2))/2
    vel = sp.Matrix([sp.diff(x, s), 0, sp.diff(y2, s)])
    sp2 = (vel.T*H.subs({X:x, Y1:y1, Y2:y2})*vel)[0]
    assert sp.simplify(sp2-1) == 0
    print('5. Enriques Calabi-Yau: t(s) = e^s phi + f1 + e^-s f2 is a unit-speed geodesic')
    for _ in range(20000):
        p, a, b = (random.randint(0, 6) for _ in range(3))
        if p == a == b == 0: continue
        z = random.uniform(0, 12)
        m = lambda z: p*math.exp(z)+a+b*math.exp(-z)
        T = lambda z: p*math.exp(-z)+a*math.exp(z)+b
        assert math.log(m(0)/m(z)) <= z+1e-9 and math.log(T(0)/T(z)) <= z+1e-9
    print('   all sampled curves and divisors have log ratio <= s, attained by f1.phi and phi')

# ---------------------------------------------------------------- 6. six dimensions
def sixd(N=20000):
    print('6. six dimensions: min over pairs of  sup_C log(C.J0/C.J1) - d')
    surf = {}
    for n in range(0, 9):
        if n == 1: pass
        # basis f, sigma: f^2=0, f.sigma=1, sigma^2=-n ; curves f and sigma
        surf['F%d' % n] = ([[0,1],[1,-n]], [[1,0],[0,1]])
    for k in range(2, 6):
        Q = [[0]*(k+1) for _ in range(k+1)]
        Q[0][0] = 1
        for i in range(1, k+1): Q[i][i] = -1
        cur = []
        for i in range(1, k+1):
            v = [0]*(k+1); v[i] = 1; cur.append(v)
        for i, j in itertools.combinations(range(1, k+1), 2):
            v = [0]*(k+1); v[0] = 1; v[i] = v[j] = -1; cur.append(v)
        if k == 5: cur.append([2]+[-1]*5)
        surf['dP%d' % k] = (Q, cur)
    for name, (Q, cur) in surf.items():
        n = len(Q)
        dot = lambda a, b: sum(a[i]*Q[i][j]*b[j] for i in range(n) for j in range(n))
        def ample():
            while True:
                if name[0] == 'F':
                    m = -Q[1][1]; b = math.exp(random.uniform(-4, 4)); a = m*b+math.exp(random.uniform(-4, 4))
                    J = [a, b]
                else:
                    J = [1.0]+[-random.uniform(0, 1)**random.choice([1, 4]) for _ in range(n-1)]
                if all(dot(J, C) > 0 for C in cur) and dot(J, J) > 1e-9:
                    r = math.sqrt(dot(J, J)); return [z/r for z in J]
        lo = 9e9
        for _ in range(N//n):
            J0, J1 = ample(), ample()
            d = math.acosh(max(1.0, dot(J0, J1)))
            A = max(math.log(dot(C, J0)/dot(C, J1)) for C in cur)
            lo = min(lo, A-d)
        assert lo > -1e-6
        print('   %-4s %.2e' % (name, lo), end='')
    print()

if __name__ == '__main__':
    identity(); two_points(); bicubic(); asymptotics(); enriques(); sixd()
    print('all checks passed')
