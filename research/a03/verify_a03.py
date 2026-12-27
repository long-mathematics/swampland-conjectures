"""Checks for papers/domain-wall-symmetry.pdf (A03). Exact arithmetic, standard library only.

1. Domain-wall charges in type IIA on CP^3: K(CP^3)=Z[x]/x^4 with x=L-1, the monodromy b->b+1 is
   multiplication by L, and an NS5-brane on CP^2 emits x*y for flux class y.
2. Scalar Laplacian on S^7/Gamma for the round and the squashed Einstein metric.
3. Exact discrete group for the type IIA Calabi-Yau orientifold couplings (5.16) of arXiv:2003.09740.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, comb, prod
import random

def det(M):
    M = [list(map(Q, r)) for r in M]; n = len(M); d = Q(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i]), None)
        if p is None: return 0
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]; M[r] = [a-f*b for a, b in zip(M[r], M[i])]
    return int(d)
def torsion(rel, ncol):
    """(free rank, torsion order) of Z^ncol / rows(rel), from determinantal divisors"""
    for r in range(min(len(rel), ncol), 0, -1):
        g = 0
        for R in combinations(range(len(rel)), r):
            for C in combinations(range(ncol), r):
                g = gcd(g, det([[rel[i][j] for j in C] for i in R]))
        if g: return ncol-r, g
    return ncol, 1

# ---------------------------------------------------------------- 1. K-theory of CP^3
def mul(p, q):
    r = [0]*4
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            if i+j < 4: r[i+j] += a*b
    return r
x = [0, 1, 0, 0]; L = [1, 1, 0, 0]
# Chern character of x=e^h-1 up to h^3, to compare with the Page charge k/2+a
ch = {0: [1, 0, 0, 0], 1: [0, 1, Q(1, 2), Q(1, 6)], 2: [0, 0, 1, 1], 3: [0, 0, 0, 1]}
def chern(y): return [sum(y[i]*ch[i][d] for i in range(4)) for d in range(4)]
for k in range(1, 41):
    for a in range(-3, k+3):
        for b in (-2, 0, 5):
            y = [0, k, a, b]; e = mul(x, y); assert e == [0, 0, k, a]
            assert [u-v for u, v in zip(mul(L, y), y)] == e
            assert chern(y)[2] == a+Q(k, 2)                     # Page charge of D4 on CP^1
            free, t = torsion([e], 4); assert (free, t) == (3, gcd(k, a))
    # k walls of class x^2 bring the vacuum a=0 back to itself, by the gauge shift b->b+1
    y = [0, k, 0, 7]; assert [u+v for u, v in zip(y, [0, 0, k, 0])] == mul(L, y)
print('1. K(CP^3): NS5 on CP^2 emits (k,a) in (D4,D2) charge; torsion Z_gcd(k,a); a=0 gives Z_k. k<=40')

# ---------------------------------------------------------------- 2. spectra
# multiplicity of Z_k invariant harmonics of level n on S^7: polynomials of bidegree (p,q), p+q=n, p=q mod k
def bideg(p, q): return comb(p+3, 3)*comb(q+3, 3)-(comb(p+2, 3)*comb(q+2, 3) if p and q else 0)
for n in range(8): assert sum(bideg(p, n-p) for p in range(n+1)) == comb(n+7, 7)-(comb(n+5, 7) if n > 1 else 0)
for k in range(2, 200):
    first = next(n for n in range(1, 10) if any((2*p-n) % k == 0 for p in range(n+1)))
    assert first == 2 and first*(first+6) == 16
def ricci(l2):                      # Duff-Nilsson-Pope, base = unit S^4, fibre scaled by l2
    return 3-Q(3, 2)*l2, l2+1/(2*l2)
for l2, lam in ((Q(1), Q(16)), (Q(1, 5), Q(80, 9))):
    r, s = ricci(l2); assert r == s
    c = r/6                         # rescale the metric by c so that Ric=6g
    ev = [l*(l+3)/c for l in range(1, 6)]; assert ev[0] == lam
    print('2. fibre^2=%s: Ric=6g, first S^4 eigenvalue %s, m^2 L^2=%s, m^2/|Lambda|=%s, Lichnerowicz bound 7'
          % (l2, ev[0], ev[0]/4, ev[0]/12)); assert ev[0] >= 7
for j in range(1, 6):               # round case: Delta=3+j solves Delta(Delta-3)=m^2 L^2
    assert Q(2*j*(2*j+6), 4) == (3+j)*j

# ---------------------------------------------------------------- 3. Calabi-Yau orientifolds
random.seed(3); n_cases = 0
for h in (1, 2, 3):
    for m, p in product((1, 2, 3, -2), (1, 2, 4)):
        for _ in range(12):
            e = [random.randint(-10**6, 10**6) for _ in range(h)]
            rel = [[e[i]]+[m if j == i else 0 for j in range(h)] for i in range(h)]  # NS5 on the i-th 4-cycle
            assert torsion(rel+[[p]+[0]*h], h+1) == (0, abs(p)*abs(m)**h)            # with H flux p
            free, t = torsion(rel, h+1); g = gcd(m, *e)                              # without H flux
            assert (free, t) == (1, abs(m)**(h-1)*g) and t <= abs(m)**h; n_cases += 1
print('3. Calabi-Yau orientifold couplings: torsion |p||m|^h with H flux, at most |m|^h without, for %d random F4 fluxes up to 10^6' % n_cases)
print('all checks passed')
