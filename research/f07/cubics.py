"""Exact identities for the moving triples in cubics.md. Run without -O."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

import sympy as sp

if not __debug__:
    raise RuntimeError("run with assertions enabled")
root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root/"research"))
from referee_f07 import compute, signed_terms

# Rows indexed by h, columns by k of the same parity, in increasing order.
CA = ((1, 0, -1), (0, -1, 1), (-1, 1, 0),
      (1, 0, -1), (0, -1, 1), (-1, -2, 0))
CB = ((0, -1, 1), (0, 2, 1), (-2, 0, -1),
      (1, 0, 2), (-1, -2, 0), (-1, 1, 0))


def groups():
    for h in range(6):
        for k in range(h % 2, 6, 2):
            j = (k - 2 * (h % 2)) % 6
            n = (k + 2 * (1 - h % 2)) % 6
            yield CA[h][k//2], [('012435', (h, 4, k)), ('012534', (h, j, 0)),
                                 ('012534', (h, k, 4))]
            yield CB[h][k//2], [('031524', (k, h, 0)), ('031524', (n, h, 2)),
                                 ('021534', (n, h, 2))]
    yield -3, [('012435', (0, 4, 0))]
    yield 3, [('031524', (2, 2, 2))]


def residual(h):
    for j, k in product(range(0, 6, 2), repeat=2):
        yield '012435', (j, h, k)
        yield '012534', (j, k, h)


def coefficients(terms):
    # Power basis in Z[u], u^4=u^2-1, u^6=-1. Keys are residue exponents.
    z = defaultdict(lambda: [0]*4)
    for weight, planes in terms:
        for perm, shifts in planes:
            pi = list(map(int, perm))
            assert sorted(pi) == list(range(6)) and len(shifts) == 3
            sign = (-1)**sum(a > b for j, a in enumerate(pi) for b in pi[j+1:])
            for degrees in product(range(5), repeat=3):
                a = [0]*6
                t = 0
                for i, d in enumerate(degrees):
                    a[pi[2*i]], a[pi[2*i+1]] = d, 4-d
                    t += (2*shifts[i]+1)*(d+1)
                w = weight*sign*(-1)**(t//6)
                r = t % 6
                v = z[tuple(a)]
                if r < 4:
                    v[r] += w
                else:
                    v[r-2] += w
                    v[r-4] -= w
    return {a: tuple(v) for a, v in z.items() if any(v)}


def flux():
    terms = signed_terms(root/"papers"/"fermat-curve.tex")
    assert terms == signed_terms(root/"papers"/"physical-tadpole.tex")
    z = compute(terms)  # independently by Jacobian determinants
    rem = [(1, list(residual(1))), (2, list(residual(3)))]
    r = coefficients(rem)
    assert len(r) == 8 and all(a[0] == a[1] == a[5] == 2 for a in r)
    result = coefficients(list(groups()) + rem)
    assert result == {a: tuple(3*x for x in v) for a, v in z.items()}
    print("3 G_b checked on all residue coordinates. Invariant remainder:", len(r))


def identities():
    r, t, m, H, x, y, z, w, R, T = sp.symbols("r t m H x y z w R T")
    Q = (x**2+y**2+z**2+(1+H**2+2*H*(m-2*r*t))*w**2
         +2*(r*x*y+t*y*z+m*x*z+(t-H*r)*x*w
             +(2*r*t-m-H)*y*w+(r-H*t)*z*w))
    assert sp.rem(sp.expand(Q.subs({x: R*(y-H*w), z: (-2*r-R)*w})),
                  R**2+2*r*R+1, R) == 0
    assert sp.rem(sp.expand(Q.subs({y: T*z+H*w, x: T*w})),
                  T**2+2*t*T+1, T) == 0

    a, b, c, p, d, e, f, u = sp.symbols("a b c p d e f u")
    A = (d-u**9*f)*(e-u*f)*(e-u**9*f)
    B = (d-u*f)*(d-u**5*f)*(e-u**5*f)
    S = d**3+e**3-u**3*f**3
    S1 = d**3+e**3+u**3*f**3
    N = sp.prod((d-u**j*f)*(e-u**j*f) for j in (3, 7, 11))
    for expr in (S**2-2*A*B, S1**2-2*N):
        assert sp.rem(sp.expand(expr-d**6-e**6-f**6), u**4-u**2+1, u) == 0
    # Hesse factors with v^3=R or T. The three linear factors are
    # a-v*b+p*v^2*c and b-v*c-p/v*a, respectively.
    v = sp.Symbol("v")
    roots = [v*u**j for j in (0, 4, 8)]
    y0 = b**3 - 3*p*a*b*c
    expr1 = sp.prod(a-l*b+p*l**2*c for l in roots)-a**3+v**3*y0-v**6*p**3*c**3
    expr2 = sp.prod(b-l*c-p/l*a for l in roots)-y0+v**3*c**3+p**3/v**3*a**3
    for expr in (expr1, expr2):
        assert sp.rem(sp.cancel(expr).as_numer_denom()[0], u**4-u**2+1, u) == 0
    print("Quadratic form, central sextics and both Hesse factorizations checked.")


def nodes():
    # Entries are exponents of u in the coordinates d,e,f.
    # At vertex 12 of A and 13 of B all coordinates are nonzero.
    # For the checks below a zero coordinate is recorded by None.
    A = [(9, 1, 0), (9, 9, 0), (0, None, None)]
    B = [(None, 0, None), (1, 5, 0), (5, 5, 0)]
    # Sections on the three lines for each k are c or a as in §4.
    def check(verts, sections, omitted):
        for (i, j), vertex in zip(((0, 1), (0, 2), (1, 2)), verts):
            if (i, j) in omitted:
                continue
            r, s = sections[i]
            t, v = sections[j]
            assert vertex[r] is not None and vertex[t] is not None
            assert (vertex[r]+s-vertex[t]-v) % 12 == 0
    for h in range(6):
        for k in range(h%2, 6, 2):
            j = k-2*(h%2)
            n = k+2*(1-h%2)
            left = [(1, -2*k-1), (0, -2*j-1), (0, -2*k-1)]
            right = [(1, 2*k+1), (1, 2*n+1), (0, 2*n+1)]
            for l in range(3):
                assert (3*left[l][1]+3*(2*h+1)) % 12 == 0
                assert (3*right[l][1]-3*(2*h+1)) % 12 == 0
            check(A, left, {(1, 2)} if h%2 else {(0, 1), (0, 2)})
            check(B, right, {(0, 2)} if h%2 else {(0, 1), (1, 2)})
    print("All central section ratios and gluing at the unmarked vertices checked.")


if __name__ == "__main__":
    identities()
    nodes()
    flux()
