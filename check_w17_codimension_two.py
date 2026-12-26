"""Checks for the codimension-two extension of the W17 capacity note.

Needs SymPy. Exact arithmetic throughout. The analytic arguments are in
papers/w17-capacity.tex and are not certified by this script.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
import sympy as sp
from check_w24 import S as W24


def tension_signs():
    # Tension action -int e^{-b u} vol_k: S=(b g-P_par) sigma/2, s=(k-8b) sigma/2.
    a, b, k = sp.symbols("a b k")
    c = sp.expand(a*(1-b)/2-(k-8*b)/2)
    assert sp.factor(c.subs(k, 8)-(a-8)*(1-b)/2) == 0
    for K in range(1, 9):
        for num in range(-12, 25):
            B = Q(num, 4)
            f = lambda x: x*(1-B)/2-(K-8*B)/2
            if B < 1:
                x = Q(3)+max(Q(0), (K-8*B)/(1-B))
            elif B == 1:
                x = Q(4)
            else:                       # any a in (2, (8b-k)/(b-1))
                top = (8*B-K)/(B-1)
                assert top > 2
                x = (2+top)/2
            if (K, B) == (8, 1):
                assert all(f(Q(y)) == 0 for y in range(3, 50))
            else:
                assert x > 2 and f(x) > 0
    # Electric field coefficients for a>2: a/2-1 for H and a-1 for F.
    print("k<=8: some a>2 is positive for every tension type except (8,1)")


def curvature(g, x):
    n, gi = len(x), g.inv()
    G = [[[sp.simplify(sum(gi[i, l]*(sp.diff(g[l, j], x[m])+sp.diff(g[l, m], x[j])
          - sp.diff(g[j, m], x[l])) for l in range(n))/2) for m in range(n)]
          for j in range(n)] for i in range(n)]
    def R(i, j, k, l):
        return (sp.diff(G[i][j][l], x[k])-sp.diff(G[i][j][k], x[l])
                + sum(G[i][k][m]*G[m][j][l]-G[i][l][m]*G[m][j][k] for m in range(n)))
    return G, [[[[sp.simplify(R(i, j, k, l)) for l in range(n)] for k in range(n)]
                for j in range(n)] for i in range(n)]


def warped_product():
    # ds^2=-e^{2A(r)}dt^2+dr^2+q(r)^2dth^2+dy^2, one flat direction shown.
    t, r, th, y = x = sp.symbols("t r theta y", positive=True)
    A, u, q = (sp.Function(n)(r) for n in ("A", "u", "q"))
    g = sp.diag(-sp.exp(2*A), 1, q**2, 1)
    G, R = curvature(g, x)
    sign = [-1, 1, 1, 1]
    e = [sp.exp(-A), 1, 1/q, 1]         # orthonormal frame
    def F(a, b, c, d):                  # frame components, all indices down
        return sp.simplify(g[a, a]*R[a][b][c][d]*e[a]*e[b]*e[c]*e[d])
    rng = range(4)
    # Two-form indices c,d and frame pair a,b. Trace norm: full sum over a,b.
    def quad(c1, c2):
        return sp.simplify(sum(sign[d]*sign[a]*sign[b]*F(a, b, c1, d)*F(a, b, c2, d)
                               for a, b, d in product(rng, repeat=3)))
    Kq = -sp.diff(q, r, 2)/q
    A1, A2, q1 = sp.diff(A, r), sp.diff(A, r, 2), sp.diff(q, r)
    # Time contraction is minus a sum of squares, so -Q_00>=0.
    assert sp.simplify(quad(0, 0)+2*((A2+A1**2)**2+(A1*q1/q)**2)) == 0
    sub = lambda z: sp.simplify(z.subs(A, 0).doit())
    assert sub(quad(1, 1)-2*Kq**2) == 0 and sub(quad(2, 2)-2*Kq**2) == 0
    assert sub(quad(3, 3)) == 0
    # Traceless Hessian of u vanishes exactly when u'=c q.
    hr, ht = sp.diff(u, r, 2), q1*sp.diff(u, r)/q
    c = sp.symbols("c")
    assert sp.simplify((hr-ht)-q*sp.diff(sp.diff(u, r)/q, r)) == 0
    print("Warped time contraction, planar curvature square and Hessian identities passed")


def e8(maximum):
    """Doubled E8 vectors of squared length at most maximum."""
    out, lim = [], 4*maximum
    top = int(lim**.5)+1
    for par in (0, 1):
        vals = [v for v in range(-top, top+1) if v % 2 == par and v*v <= lim]
        def rec(cur, n):
            if len(cur) == 8:
                if sum(cur) % 4 == 0:
                    out.append(tuple(cur))
                return
            for v in vals:
                if n+v*v+par*(7-len(cur)) <= lim:
                    rec(cur+[v], n+v*v)
        rec([], 0)
    return out


def e8_near(c6, bound36):
    """All v=6m, m in E8+c/6, with |v|^2<=bound36 (integer c6)."""
    out = []
    for par in (0, 1):
        # lattice coordinate is z/2, z=par mod 2, sum z=0 mod 4
        cand = [[(z, 3*z+c) for z in range(-14, 15)
                 if (z-par) % 2 == 0 and (3*z+c)**2 <= bound36] for c in c6]
        def rec(i, zs, vec, n):
            if i == 8:
                if zs % 4 == 0:
                    out.append((n, tuple(vec)))
                return
            for z, v in cand[i]:
                if n+v*v <= bound36:
                    rec(i+1, zs+z, vec+[v], n+v*v)
        rec(0, 0, [], 0)
    return out


def class_norms(name, numerators, bound):
    """Minimum |m|^2 on each class of M/Gamma^vee, M=Lambda+sum Z W_j.

    A class is recorded by b and the pairings 9 m.V, 9 m.W_j mod 9.
    """
    S0, Ws = numerators[0], numerators[1:]
    best = {}
    for b in product(range(3), repeat=len(Ws)):
        blocks = []
        for h in (0, 8):
            c6 = [2*sum(x*s[h+i] for x, s in zip(b, Ws)) for i in range(8)]
            d = {}
            for n, v in e8_near(c6, 36*bound):
                # 9 m.(S/3)=3 m.S = v.S/2 with v=6m
                key = []
                for s in numerators:
                    dot = sum(p*s[h+i] for i, p in enumerate(v))
                    assert dot % 2 == 0
                    key.append(dot//2 % 9)
                key = tuple(key)
                d[key] = min(n, d.get(key, 10**9))
            blocks.append(d)
        for k1, n1 in blocks[0].items():
            for k2, n2 in blocks[1].items():
                key = (b, tuple((p+q) % 9 for p, q in zip(k1, k2)))
                best[key] = min(best.get(key, 10**9), n1+n2)
    r = len(Ws)
    assert len(best) == 3**(2*r+1), (name, len(best))
    norms = {k: Q(v, 36) for k, v in best.items()}
    fixed = {k: v for k, v in norms.items() if k[1][0] == 0}
    assert len(fixed) == 9**r
    # classes represented in Lambda: b=0
    lam = [v for k, v in norms.items() if not any(k[0]) and v]
    assert min(lam) == 2
    for label, d in (("E^vee", fixed), ("M", norms)):
        print(name, label, len(d), "classes, minimum norms",
              {str(a): c for a, c in sorted(Counter(d.values()).items())})
    return fixed


def gate():
    RR = [[1, -1]+[0]*14, [0, 0, 1, 1, 2]+[0]*11]
    f = class_norms("RR", RR, 3)
    passing = [k for k, v in f.items() if 0 < v < 1]
    W2 = Q(sum(x*x for x in RR[1]), 9)
    assert W2 == Q(2, 3) and len(passing) == 2
    expected = {((s % 3,), (0, int(9*s*W2) % 9)) for s in (1, -1)}
    # b=2 represents -W with the same pairings, up to Lambda
    assert set(passing) == expected
    g = class_norms("W24", [list(map(int, s)) for s in W24], 4)
    assert min(v for v in g.values() if v) == Q(4, 3)
    print("Below the cone limit |m|<1: RR only +-W, W24 none")
    print("RR deficit 2 pi sqrt(2/3) =", sp.N(360*sp.sqrt(sp.Rational(2, 3)), 7), "degrees")
    # The line generated by W misses lambda+W with lambda.W=-W^2.
    rr = RR[1]
    for z in e8(2):
        if (Q(sum(a*b for a, b in zip(z, rr)), 6)+W2).denominator == 1:
            break
    else:
        raise AssertionError
    print("Witness lambda =", [str(Q(a, 2)) for a in z], "so P=lambda+W is invisible to W")


if __name__ == "__main__":
    tension_signs()
    warped_product()
    gate()
