"""Exact checks for papers/tower-scalar.pdf (D05). Standard library only.

For t with t^3>0 and tangent v (t^2 v=0) let s(v)=sup_q -(q.v)/(q.t) over the charge set, and |v|^2=-3 t v^2/t^3.
The convex hull of the vectors -grad log M contains the ball of radius 1/sqrt(3) iff s(v)^2 >= |v|^2/3 for all v.
"""
from fractions import Fraction as Q
from itertools import permutations, combinations, product
import random
random.seed(5)

class Cubic:
    def __init__(s, n, d):
        s.n = n; s.K = {}
        for idx, c in d.items():
            for p in set(permutations(idx)): s.K[p] = Q(c)
    def __call__(s, a, b, c): return sum(k*a[i]*b[j]*c[l] for (i, j, l), k in s.K.items())
    def curve(s, a, b):                       # the class a.b as a covector on divisors
        e = [[int(i == j) for i in range(s.n)] for j in range(s.n)]; return [s(a, b, x) for x in e]
dot = lambda q, d: sum(x*y for x, y in zip(q, d))
def dual(rays):                               # dual of a full-dimensional simplicial cone in dimension 2 or 3
    if len(rays[0]) == 2:
        out = [[-r[1], r[0]] for r in rays]
    else:
        out = [[a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]] for a, b in combinations(rays, 2)]
    res = []
    for q in out:
        v = [dot(q, r) for r in rays]
        if all(x <= 0 for x in v): q = [-x for x in q]; v = [-x for x in v]
        assert all(x >= 0 for x in v) and any(v); res.append(q)
    return res
def slope(C, qs, t, v): return max(-dot(q, v)/dot(q, t) for q in qs if dot(q, t) > 0)
def rnd(): return Q(random.randint(1, 60), random.randint(1, 60))**random.choice((1, 1, 2, 3))

# name, cubic form, nef generators, effective generators, rigid prime divisors, nef L with L^2=0
CASES = [
 ('P(1,1,1,6,9)[18]', Cubic(2, {(0,0,0): 9, (0,0,1): 3, (0,1,1): 1}), [[1,0],[0,1]], [[1,-3],[0,1]], [[1,-3]], []),
 ('P(1,1,2,2,2)[8]', Cubic(2, {(0,0,0): 8, (0,0,1): 4}), [[1,0],[0,1]], [[1,-2],[0,1]], [[1,-2]], [[0,1]]),
 ('P2xP2[3,3]', Cubic(2, {(0,0,1): 3, (0,1,1): 3}), [[1,0],[0,1]], [[1,0],[0,1]], [], []),
 ('P1xP4[(1,1),(1,4)], first phase', Cubic(2, {(1,1,1): 5, (0,1,1): 4}), [[1,0],[0,1]], [[-1,1],[1,0]], [[-1,1]], [[1,0]]),
 ('P1xP4[(1,1),(1,4)], flop', Cubic(2, {(1,1,1): 5, (0,1,1): 4, (0,0,0): -16}), [[0,1],[-1,4]], [[-1,1],[1,0]], [[-1,1]], []),
 ('elliptic fibration over P1xP1', Cubic(3, {(0,0,0): 8, (0,0,1): 2, (0,0,2): 2, (0,1,2): 1}), [[1,0,0],[0,1,0],[0,0,1]],
  [[1,-2,-2],[0,1,0],[0,0,1]], [[1,-2,-2]], [[0,1,0],[0,0,1]]),
]
E = CASES[0][3][0]; assert CASES[0][1](E, E, E) == 9                      # P^2
E = CASES[1][3][0]; assert CASES[1][1](E, E, E) == 8*(1-3)                # ruled over a genus 3 curve
E = CASES[4][4][0]; assert CASES[4][1](E, E, E) == 9                      # P^2 after the flop
assert CASES[4][1](E, [-1, 4], [-1, 4]) == 0                                # it shrinks at 4J_2-J_1
E = CASES[5][4][0]; assert CASES[5][1](E, E, E) == 8                      # P1 x P1
for name, C, nef, eff, rigid, K3 in CASES:
    n = C.n; low = lowmov = None
    for _ in range(4000):
        c = [rnd() for _ in nef]; t = [sum(a*g[i] for a, g in zip(c, nef)) for i in range(n)]
        F = C(t, t, t); assert F > 0
        mov = dual(eff); towers = mov+[C.curve(e, t) for e in rigid]
        w = [Q(random.randint(-9, 9)) for _ in range(n)]; a = C(t, t, w)/F; v = [x-a*y for x, y in zip(w, t)]
        if not any(v): continue
        n2 = -3*C(t, v, v)/F; assert n2 > 0                                # Hodge index
        s = slope(C, towers, t, v); r = 3*s*s/n2; assert s > 0 and r >= 1, (name, t, v)
        D = [x+s*y for x, y in zip(v, t)]; assert all(dot(q, D) >= 0 for q in towers)
        th = C(t, D, D)*F/C(t, t, D)**2; assert 0 <= th < 1 and r == 1/(1-th)   # the formula of Theorem 2
        low = r if low is None else min(low, r)
        sm = slope(C, mov, t, v); rm = 3*sm*sm/n2 if sm > 0 else Q(0); lowmov = rm if lowmov is None else min(lowmov, rm)
        for Lf in K3:
            assert not any(C.curve(Lf, Lf)); a = C(t, t, Lf)/F; v = [x-a*y for x, y in zip(Lf, t)]
            s = slope(C, towers, t, v); assert 3*s*s == -3*C(t, v, v)/F
    print('%-34s 3*radius^2 >= 1 at 4000 points; smallest value found %.4f, with movable curves alone %.4f%s'
          % (name, low, lowmov, '; equality along the fibre class' if K3 else ''))

# two emergent string classes in one nef cone span a decompactification face
C = CASES[5][1]
for a, b in product(range(1, 8), repeat=2):
    D = [0, a, b]; assert C(D, D, D) == 0 and any(C.curve(D, D))
print('H1 and H2 on the last example: (aH1+bH2)^3=0 and (aH1+bH2)^2 is nonzero')
# symmetric flop F=X^3/3+2X^2Y with 64 curves: both ends of the extended cone have L^2=0
f = lambda X, Y: Q(X**3, 3)+2*X*X*Y
assert all(f(X+4*Y, -Y) == f(X, Y)-Q(64, 6)*Y**3 for X in range(-6, 7) for Y in range(-6, 7))
print('symmetric flop: F(X+4Y,-Y)=F(X,Y)-(64/6)Y^3')
# normalization: F=xyz, the curve dual to x is a circle decompactification with rate^2=4/3; a string on L=(1,0,0) has 1/3
C = Cubic(3, {(0,1,2): 1}); t = [Q(1)]*3
for q, r2 in (([1,0,0], Q(4,3)), ([0,1,1], Q(1,3))):                       # maximize (q.v/q.t)^2/|v|^2 exactly
    best = max((dot(q, v)/dot(q, t))**2/(-3*C(t, v, v)/C(t, t, t)) for v in product(range(-6, 7), repeat=3) if sum(v) == 0 and any(v))
    assert best == r2
print('normalization: Kaluza-Klein rate^2 4/3, string rate^2 1/3')

# ---------------------------------------------------------------- six dimensions
def six(M, curves, J, tries=1500):
    n = len(M); ip = lambda a, b: sum(M[i][j]*a[i]*b[j] for i in range(n) for j in range(n)); low = None
    for _ in range(tries):
        c = [rnd() for _ in J]; t = [sum(a*g[i] for a, g in zip(c, J)) for i in range(n)]; N = ip(t, t); assert N > 0
        w = [Q(random.randint(-9, 9)) for _ in range(n)]; a = ip(t, w)/N; v = [x-a*y for x, y in zip(w, t)]
        if not any(v): continue
        s = max(-ip(q, v)/ip(q, t) for q in curves if ip(q, t) > 0); r = s*s/(-ip(v, v)/N); assert s > 0 and r >= 1
        low = r if low is None else min(low, r)
    return low
for n in (0, 1, 2, 3, 4, 6, 8, 12):
    low = six([[-n, 1], [1, 0]], [[1, 0], [0, 1]], [[1, n], [0, 1]]); assert low >= 1
def lines(k):                                                              # (-1)-curves on the blowup of P^2 in k<=6 points
    L = [[0]+[-int(i == j) for i in range(k)] for j in range(k)]
    L += [[1]+[int(i in s) for i in range(k)] for s in combinations(range(k), 2)]
    L += [[2]+[int(i in s) for i in range(k)] for s in combinations(range(k), 5)]
    return L
for k in (3, 4, 5, 6):
    M = [[(1 if i == 0 else -1) if i == j else 0 for j in range(k+1)] for i in range(k+1)]; L = lines(k)
    neg = [[x[0]]+[y for y in x[1:]] for x in L]
    J = [[3]+[1]*k, [1]+[0]*k]+[[1]+[int(i == j) for i in range(k)] for j in range(k)]
    assert six(M, neg, J, 400) >= 1
assert len(lines(6)) == 27
print('six dimensions: 4*radius^2 >= 1 for Hirzebruch bases n=0..12 and del Pezzo bases with 3 to 6 blowups')
print('all checks passed')
