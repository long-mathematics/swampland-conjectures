#!/usr/bin/env python3
"""Checks for papers/minimal-loop.pdf (catalog entry G07).  Needs mpmath.

1. R^2 coupling of IIB on (T^4 x E)/Z_n, n = 4, 6, from fixed points of the rotation on T^4.
2. Invariance under Gamma_1(n) and the cusp data that exclude any larger duality group.
3. Cusps, elliptic points and areas; the shortest closed geodesic for n = 4.
"""
from fractions import Fraction as Q
from math import gcd
import itertools
import mpmath as mp
mp.mp.dps = 40

def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def fixed(n, r):                                    # fixed points of diag(z, 1/z)^r on T^4, z = exp(2 pi i/n)
    return 0 if r % n == 0 else int(mp.nint(abs(1 - mp.expjpi(mp.mpf(2*r)/n))**4))

FRAMES = {4: {1: -4, 2: 6, 4: 4}, 6: {1: -4, 2: 5, 3: 4, 6: 1}}
for n, frame in FRAMES.items():
    # weight of a pair (r,s) of boundary conditions depends on the subgroup dZ_n generated; Euler number 24
    pair = {(r, s): fixed(n, gcd(gcd(r, s), n)) for r in range(n) for s in range(n)}
    assert sum(pair.values()) == 24*n
    w = {d: fixed(n, d) for d in divisors(n)}
    # w(gcd = d) = sum_{e | d} c_e, where c_e weights maps with values in L_e, a sublattice of index e
    c = {}
    for d in divisors(n): c[d] = w[d] - sum(c[e] for e in divisors(d) if e != d)
    # L_e contributes (c_e/e) log(U|eta(U)|^4), U = n tau/e
    assert {n//e: Q(c[e], e) for e in divisors(n) if c[e]} == {a: Q(m) for a, m in frame.items()}
    print(f"n = {n}: fixed points {[w[d] for d in divisors(n)]}, eta product {frame}")

def eta(t):                                         # Dedekind eta after reduction to the fundamental domain
    f = mp.mpf(1); t = mp.mpc(t)
    while True:
        t -= mp.nint(t.real)
        if abs(t) >= 1 - mp.mpf(10)**-30: break
        f /= mp.sqrt(abs(t)); t = -1/t              # |eta(t)| = |eta(-1/t)| / sqrt|t|
    return f*abs(mp.eta(t)) if hasattr(mp, 'eta') else f*abs(mp.exp(1j*mp.pi*t/12)*mp.qp(mp.exp(2j*mp.pi*t)))
def F(n, t):
    fr = FRAMES[n]; k = mp.mpf(sum(fr.values()))/2
    return t.imag**k * mp.fprod(eta(a*t)**(2*m) for a, m in fr.items())
def act(g, t): a, b, c, d = g; return (a*t + b)/(c*t + d)

for n in FRAMES:
    pts = [mp.mpc('0.137', '0.61'), mp.mpc('-0.3141', '0.257'), mp.mpc('0.442', '1.13')]
    group = [(a, b, c, d) for a, b, c, d in itertools.product(range(-13, 14), repeat=4) if a*d - b*c == 1 and c % n == 0 and d % n == 1]
    assert len(group) > 60
    for t in pts:
        for g in group[::7]: assert abs(F(n, act(g, t))/F(n, t) - 1) < mp.mpf(10)**-25
    fricke = max(abs(mp.log(F(n, -1/(n*t))/F(n, t))) for t in pts)
    assert fricke > mp.mpf('0.1')                   # the Fricke involution is not a duality of this model

    # cusps x = 1/d: F = A y^k exp(-4 pi o y) with local height y normalised to width one
    N = n; k = Q(sum(FRAMES[n].values()), 2); data = {}
    for d in divisors(N):
        assert gcd(d, N//d) <= 2                    # one cusp per divisor for N = 4, 6
        width = N//gcd(d*d, N)
        o = Q(width, 24)*sum(Q(gcd(d, a)**2*m, a) for a, m in FRAMES[n].items())
        y = mp.mpf(12)                              # sigma(z) = 1/d + ...: use (1 0; d 1)(width z)
        t = act((1, 0, d, 1), mp.mpc('0.21', width*y))
        A = F(n, t)*mp.exp(4*mp.pi*mp.mpf(o.numerator)/o.denominator*y)/y**(mp.mpf(k.numerator)/k.denominator)
        data[d] = (width, o, A)
    assert sum(w for w, _, _ in data.values()) == N*mp.fprod(1 + mp.mpf(1)/p for p in (2, 3) if N % p == 0)
    assert sum(o for _, o, _ in data.values()) == k*sum(w for w, _, _ in data.values())/12
    # y -> c y maps (o, A) to (o/c, A c^k ...): the scale-free number is A / o^k; o = 0 is separate
    inv = {d: (mp.mpf(0) if o == 0 else A/(mp.mpf(o.numerator)/o.denominator)**(mp.mpf(k.numerator)/k.denominator)) for d, (_, o, A) in data.items()}
    vals = sorted(inv.values()); assert all(b - a > mp.mpf('1e-6')*(1 + b) for a, b in zip(vals, vals[1:]))
    for d, (w, o, A) in data.items(): print(f"  Gamma_0({N}) cusp 1/{d}: width {w}, order {o}, A = {mp.nstr(A, 12)}, A/o^k = {mp.nstr(inv[d], 12)}")
    index = sum(w for w, _, _ in data.values()); cusps = len(data)
    elliptic = sum((x*x + 1) % N == 0 for x in range(N)) + sum((x*x + x + 1) % N == 0 for x in range(N))
    assert elliptic == 0 and Q(index, 6) == cusps - 2   # area/(2 pi) = index/6 = 2g - 2 + cusps with g = 0
    print(f"  no elliptic points, genus 0, {cusps} inequivalent cusps, area {index}*pi/3: the duality group acting on tau is Gamma_0({N})")

# shortest closed geodesic on Gamma_0(4)\H
tr = {abs(a + d) for a, b, c, d in itertools.product(range(-9, 10), repeat=4) if a*d - b*c == 1 and c % 4 == 0}
assert min(t for t in tr if t > 2) == 6 and all(t % 4 == 2 for t in tr)
L = 2*mp.acosh(3); assert abs(L - 2*mp.log(3 + 2*mp.sqrt(2))) < 1e-30
a, b, c, d = 1, 1, 4, 5
disc = mp.sqrt((a + d)**2 - 4); r = [((a - d) + s*disc)/(2*c) for s in (1, -1)]
z = mp.mpc((r[0] + r[1])/2, abs(r[0] - r[1])/2); zz = act((a, b, c, d), z)
dist = mp.acosh(1 + abs(z - zz)**2/(2*z.imag*zz.imag)); assert abs(dist - L) < 1e-25
print('shortest closed geodesic: hyperbolic length', mp.nstr(L, 8), ', in canonical Planck units', mp.nstr(L/mp.sqrt(2), 8))

# ---- the 32 models with lambda = 1: genus of the group acting on tau ----
def S(x): return {int(a.split('^')[0]): int(a.split('^')[1]) for a in x.split()}
BAL = ['1^24', '1^8 2^8', '1^6 3^6', '1^4 2^2 4^4', '1^4 5^4', '1^2 2^2 3^2 6^2', '1^3 7^3', '1^2 2^1 4^1 8^2', '1^2 11^2',
       '1^1 2^1 7^1 14^1', '1^1 3^1 5^1 15^1', '1^8 2^-8 4^8', '1^4 2^-2 4^-2 8^4', '1^3 3^-2 9^3', '1^2 2^-2 3^2 4^2 6^-2 12^2']
PAIR = ['1^4 2^1 3^-4 6^5', '1^5 2^-4 3^1 6^4', '1^2 2^1 5^-2 10^3', '1^3 2^-2 5^1 10^2', '1^1 2^2 3^1 4^-2 12^2', '1^2 3^-2 4^1 6^2 12^1']
TOR = ['1^-8 2^16', '1^-3 3^9', '1^-4 2^6 4^4', '2^-4 4^8', '1^-1 5^5', '1^-4 2^5 3^4 6^1', '1^-2 2^4 3^-2 6^4', '1^-1 2^-1 3^3 6^3',
       '1^-2 2^3 4^1 8^2', '1^-2 2^3 5^2 10^1', '1^-2 2^2 3^2 4^1 12^1']
def phi(n): return sum(gcd(i, n) == 1 for i in range(1, n+1))
def genus1(N):                                      # genus of X_1(N)
    if N <= 4: return 0
    p = [q for q in range(2, N+1) if N % q == 0 and all(q % r for r in range(2, q))]
    psi = Q(N*N)
    for q in p: psi *= 1 - Q(1, q*q)
    return 1 + psi/24 - Q(sum(phi(d)*phi(N//d) for d in divisors(N)), 4)
seen = []
for kind, names in (('balanced', BAL), ('pair', PAIR), ('torus', TOR)):
    for name in names:
        fr = S(name); N = max(fr); assert sum(a*m for a, m in fr.items()) == 24
        assert (fr == {a: fr.get(N//a, 0) for a in fr}) == (kind == 'balanced')
        seen.append((name, N, genus1(N)))
        if genus1(N) > 0:
            assert kind == 'balanced'
            FRAMES[N] = fr; t = mp.mpc('0.137', '0.61')  # the R^2 coupling is invariant under the Fricke involution
            assert abs(F(N, -1/(N*t))/F(N, t) - 1) < mp.mpf(10)**-20
print('models with lambda = 1:', len(seen), '; positive genus of X_1(N):', [(n, int(g)) for _, n, g in seen if g > 0])
assert len(seen) == 32 and [(n, g) for _, n, g in seen if g > 0] == [(11, 1), (14, 1), (15, 1)]

# The weight-two form f on X_1(N) = genus one satisfies f(-1/(N t)) = N t^2 f(t): f dt -> -... , so W_N acts by -1 on f(t) dt.
CUSP = {11: {1: 2, 11: 2}, 14: {1: 1, 2: 1, 7: 1, 14: 1}, 15: {1: 1, 3: 1, 5: 1, 15: 1}}
def ceta(t): q = mp.exp(2j*mp.pi*t); return mp.exp(1j*mp.pi*t/12)*mp.qp(q)
for N, fr in CUSP.items():
    f = lambda t: mp.fprod(ceta(a*t)**m for a, m in fr.items())
    for t in (mp.mpc('0.05', '0.3'), mp.mpc('-0.1', '0.27')):
        pull = f(-1/(N*t))/(N*t*t)                  # coefficient of dt in the pull-back of f dt
        assert abs(pull/f(t) + 1) < mp.mpf(10)**-20
    print(f"N = {N}: the Fricke involution acts by -1 on the holomorphic one-form, so the quotient has genus 0")
print('all checks passed')
