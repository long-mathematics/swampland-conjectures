"""Checks for papers/w17-torsion-fivebranes.tex. Standard library only.

Exact lattice arithmetic, a small spectrum search and a numerical test of the
brane-antibrane potential. The fivebrane effective theory is an input.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import pi, exp, sqrt, cos, log, ceil, floor
from check_w24 import S as W24, e8roots2

ROOTS = [tuple(Q(x, 2) for x in r) for r in e8roots2()]
V0 = tuple(Q(x, 3) for x in (1, -1, 0, 0, 0, 0, 0, 0))
W = tuple(Q(x, 3) for x in (0, 0, 1, 1, 2, 0, 0, 0))
U = tuple(Q(x, 10) for x in (-11, -9, -13, 7, 3, 1, 9, 1))   # V0+a
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
add = lambda a, b, n=1: tuple(x+n*y for x, y in zip(a, b))
dist = lambda t: min(t % 1, -t % 1)


def model():
    assert len(ROOTS) == 240 and dot(V0, V0) == Q(2, 9) and 3*dot(W, W) == 2
    assert dot(V0, W) == 0
    both = [r for r in ROOTS if dot(r, V0).denominator == dot(r, W).denominator == 1]
    assert len(both) == 36                       # SU(3) x SU(6) x U(1)
    gen = [r for r in ROOTS if dot(r, U).denominator == dot(r, W).denominator == 1]
    assert all(dot(r, U).denominator in (1, 5) for r in ROOTS)
    print("RR data pass. Roots surviving at a=0:", len(both), " at the chosen holonomy:", len(gen))
    # H_1: coinvariants of the rotation on Z[w]+Z[w], 1-w has determinant 3 on each.
    assert (1-0)*(0-(-2))-(1)*(-1) == 3          # det(1-theta), theta e1=e2, e2=-e1-e2


def size_modes():
    """Zero modes X=E_beta with beta.v=+-1/3 mod 1, and the gap delta."""
    def scan(v):
        ts = [dot(r, v) for r in ROOTS]
        zero = sum(dist(t-Q(1, 3)) == 0 for t in ts)
        return zero, min([min(dist(t-Q(1, 3)), dist(t+Q(1, 3))) for t in ts]+[Q(1, 3)])
    at0 = [scan(add(V0, W, f)) for f in range(3)]
    atu = [scan(add(U, W, f)) for f in range(3)]
    assert [z for z, _ in at0] == [57, 84, 84]
    assert [z for z, _ in atu] == [0, 0, 0] and min(d for _, d in atu) == Q(1, 15)
    assert scan((Q(0),)*8) == (0, Q(1, 3))
    print("Size zero modes, wall 1: a=0", [z for z, _ in at0], " chosen holonomy", [z for z, _ in atu],
          " gap 1/15. Wall 2: none, gap 1/3")


def endpoints():
    m = [r for r in ROOTS if dot(r, W) % 1 == Q(1, 3)]
    assert len(m) == 81
    print("Roots with m.W=1/3 mod 1, usable as confined charges:", len(m))


def lightest(P, s, t, box=9):
    """min of alpha' m^2/4 - p_5^2/2 at winding class s, hexagonal plane t=R^2/alpha'."""
    P2, PW, W2, best = float(dot(P, P)), float(dot(P, W)), float(dot(W, W)), 1e9
    for w1, w2 in product(range(-3, 4), repeat=2):
        if (w1+w2-s) % 3:
            continue
        n = w1+w2
        # P represents its class with n=s; shift the pairing to the actual winding
        c = -PW+n*W2/2
        for a, b in product(range(-box, box+1), repeat=2):
            k = (a+c, b+c)
            kk = 4/(3*t)*(k[0]**2+k[0]*k[1]+k[1]**2)
            ww = t*(w1*w1-w1*w2+w2*w2)
            kw = k[0]*w1+k[1]*w2
            lev = P2/2+kw-1
            if abs(lev-round(lev)) > 1e-9:
                continue                          # not a lattice vector of this class
            left, right = P2/2+(kk+ww)/4+kw/2-1, (kk+ww)/4-kw/2
            best = min(best, max(left, right))
    return best


def spectrum():
    t = 10.0
    shells = {0: [], 1: []}
    small = [tuple(Q(x, 2) for x in z) for z in e8_doubled(4)]
    for s in (0, 1):
        seen = {}
        for l in small:
            P = add(l, W, s)
            key = (dot(P, P), dot(P, W) % 1)
            if dot(P, P) and key not in seen:
                seen[key] = P
        for (n, _), P in sorted(seen.items())[:12]:
            mu = lightest(P, s, t)
            shells[s].append((n, mu-float(n)/2))
    assert all(x < 0 for _, x in shells[0])
    assert all(x > 0 for n, x in shells[1] if n < t-2)
    assert any(n < t-2 for n, _ in shells[1])
    print("R^2=10 alpha': unwound sites tested", len(shells[0]), "all superextremal;",
          "wound sites with P^2<8 tested", sum(n < 8 for n, _ in shells[1]), "all subextremal")
    print("  excess alpha'm^2/4-P^2/2 at P^2=2/3:", round(dict(shells[1])[Q(2, 3)], 4))


def e8_doubled(top):
    out, lim = [], 4*top
    b = int(sqrt(lim))
    for par in (0, 1):
        vals = [v for v in range(-b-1, b+2) if v % 2 == par and v*v <= lim]
        def rec(c, n):
            if len(c) == 8:
                if sum(c) % 4 == 0:
                    out.append(tuple(c))
                return
            for v in vals:
                if n+v*v+par*(7-len(c)) <= lim:
                    rec(c+[v], n+v*v)
        rec([], 0)
    return out


def circle(y, t, c, der=False):
    if t < c*c/12:
        z = [(y+m*c, exp(-(y+m*c)**2/(4*t))/sqrt(4*pi*t)) for m in range(-7, 8)]
        return sum(g*((x*x/(4*t*t)-1/(2*t)) if der else 1) for x, g in z)
    z = [(2*pi*m/c) for m in range(-7, 8)]
    return sum(exp(-k*k*t)*cos(k*y)/c*(-k*k if der else 1) for k in z)


def plane(t, der=False):
    """Heat kernel on the unit hexagonal torus between two fixed points."""
    zx, zy, A, h = 0.0, 1/sqrt(3), sqrt(3)/2, 0.0
    rng = range(-6, 7)
    if t < A/12:
        for i, j in product(rng, rng):
            x, y = i-j/2+zx, j*sqrt(3)/2+zy
            g = exp(-(x*x+y*y)/(4*t))/(4*pi*t)
            h += g*(((x*x+y*y)/(8*t*t)-1/(2*t)) if der else 1)   # mean over directions
        return h
    for i, j in product(rng, rng):
        kx, ky = 2*pi*i, 2*pi*(i+2*j)/sqrt(3)
        g = exp(-(kx*kx+ky*ky)*t)*cos(kx*zx+ky*zy)/A
        h += g*(-(kx*kx+ky*ky)/2 if der else 1)
    return h


def integral(f, lo=-12.0, hi=6.0, n=900):
    d = (hi-lo)/n
    return sum((1 if i in (0, n) else 4 if i % 2 else 2)*f(exp(lo+i*d))*exp(lo+i*d) for i in range(n+1))*d/3


def forces():
    # Transverse space R^2 x T^2 x S^1 in units of the torus side. c is the full circle.
    out = []
    for c in (0.5, 1.0, 2.0):
        g = [integral(lambda t: (circle(y*c/16, t, c)-circle(c/2, t, c))*plane(t)/(4*pi*t)) for y in range(9)]
        assert all(a > b for a, b in zip(g, g[1:]))
        T = exp(6.0)
        gyy = integral(lambda t: circle(0, t, c, True)*plane(t)/(4*pi*t))
        gxx = integral(lambda t: -circle(0, t, c)*plane(t)/(8*pi*t*t))-1/(8*pi*T*c*sqrt(3)/2)
        gzz = integral(lambda t: circle(0, t, c)*plane(t, True)/(4*pi*t))
        assert gyy < 0 and gxx < 0 < gzz and abs(gyy+2*gxx+2*gzz) < 1e-6
        out.append((c, g[0], gyy, gxx, gzz))
        print("circle %.1f: g(0)-g(c/2)=%.5f  G_yy=%.4f  G_xx=%.4f  G_zz=%.4f" % out[-1])
    # y1,y2 on the interval: V=-[g(y1-y2)+g(y1+y2)] is minimal exactly at the two walls.
    return out


def tension():
    # 2 kappa^2 T5=(2 pi)^2 alpha', A1=(sqrt3/2)(2 pi R)^2, m_W=R/alpha', m_gamma=2 pi/(3 l)
    x = (2*pi)**2/(sqrt(3)/2*(2*pi)**2)          # kappa_5^2 T alpha' m_W^2
    assert abs(x-2/sqrt(3)) < 1e-12
    r = lambda l: min(x*3*l/(2*pi), sqrt(3))       # l in units of R
    assert abs(r(pi)-sqrt(3)) < 1e-12 and max(r(.1*i) for i in range(1, 200)) < 16/7
    print("kappa_5^2 T alpha' m_W^2 = 2/sqrt3; ratio to the photon mass at most sqrt3 < 16/7")


def w24():
    S = [list(map(int, s)) for s in W24]
    bad = []
    for v in product(range(3), repeat=3):
        lead = next((x for x in v if x), 0)
        if lead != 1:
            continue
        ker = [x for x in product(range(3), repeat=3) if sum(a*b for a, b in zip(x, v)) % 3 == 0]
        for r in range(3):
            f = next(x for x in product(range(3), repeat=3) if sum(a*b for a, b in zip(x, v)) % 3 == r)
            for b in (0, 8):
                s = [x[b:b+8] for x in S]
                n = 0
                for root in ROOTS:
                    p = [int(dot(root, x)) % 3 for x in s]
                    if all((x[0]*p[1]+x[1]*p[2]) % 3 == 0 for x in ker):
                        n += (p[0]+f[0]*p[1]+f[1]*p[2]) % 3 == 1
                bad.append(n)
    assert min(bad) > 0 and len(bad) == 78
    print("W24: every one of 39 fibres has size zero modes on both walls, between", min(bad), "and", max(bad))


if __name__ == "__main__":
    model(); size_modes(); endpoints(); spectrum(); forces(); tension(); w24()
