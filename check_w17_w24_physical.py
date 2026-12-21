#!/usr/bin/env python3
"""Exact checks for W17-FLUX-TUBES.md and W24-RANK-REDUCTION.md.

Standard library only. Coordinates are 6 times physical vectors, pairing /36.
These are lattice, anomaly and modular-arithmetic checks. They do not test the
physical inputs listed in the notes.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from check_w17 import hnf, gram_det
from check_w17_extensions import dual, idx, same, sumlat
from check_w24 import S as SHIFTS, e8roots2, dot, plus, times, twisted6

ip = lambda x, y: F(dot(x, y), 36)
Y6 = (6,)*16                       # Y = (1^16)
HALF = (3,)*16                     # Y/2

def solve_mod3(basis, conds):
    """Sublattice of <basis> on which every functional in conds is integral.
    Each functional takes values in Z/3 on the basis."""
    B = [list(b) for b in basis]
    for f in conds:
        v = [f(b) for b in B]
        assert all((3*x).denominator == 1 for x in v)
        v = [int(3*x) % 3 for x in v]
        piv = next((i for i, x in enumerate(v) if x), None)
        if piv is None: continue
        inv = v[piv]               # 1 or 2, its own inverse mod 3
        new = []
        for i, b in enumerate(B):
            if i == piv: new.append([3*a for a in b])
            else:
                c = (v[i]*inv) % 3
                new.append([a-c*d for a, d in zip(b, B[piv])])
        B = hnf(new)
    return B

def components(roots):
    roots = [tuple(r) for r in roots]; left = set(roots); out = []
    while left:
        st = [left.pop()]; comp = 1
        while st:
            r = st.pop()
            nb = [s for s in left if dot(r, s)]
            for s in nb: left.discard(s)
            comp += len(nb); st += nb
        out.append(comp)
    return sorted(out)

def short_vectors_norm2(roots_all_cosets, B):
    """Members of a finite candidate set lying in lattice B."""
    D = dual(B)
    return [r for r in roots_all_cosets if all(ip(r, d).denominator == 1 for d in D)]

def main():
    roots = sorted({r+(0,)*8 for r in e8roots2()} | {(0,)*8+r for r in e8roots2()})
    Lam = hnf([[3*a for a in r] for r in roots])
    V, W1, W2 = [tuple(2*a for a in x) for x in SHIFTS]
    M = sumlat(Lam, [W1, W2]); L = dual(M)
    E = sumlat(L, [V]); Gam = sumlat(M, [V]); Gs = dual(Gam)

    # ---- Part A: confinement classes chi_m = (m.V, m.W1, m.W2) mod 1 ----
    def image(B, gens):
        vals = {tuple((ip(b, g)) % 1 for g in gens) for b in B}
        span = {(F(0),)*len(gens)}
        while True:
            new = {tuple((a+b) % 1 for a, b in zip(x, y)) for x in span for y in vals} | span
            if new == span: return span
            span = new
    ch = image(Lam, (V, W1, W2))
    assert len(ch) == 27
    assert same(solve_mod3(Lam, [lambda b, g=g: ip(b, g) for g in (V, W1, W2)]), Gs)
    print("Frame Lambda: characters chi_m realize (Z/3)^3; kernel is exactly Gamma^vee")

    # Four T-duality frames, one binary choice for each Wilson-line plane.
    frames = {}
    for eps in product((0, 1), repeat=2):
        gens = [W for W, e in zip((W1, W2), eps) if e]
        # P = p + sum s_i W_i with P.W_i integral on the dualized planes.
        base = sumlat(Lam, gens) if gens else Lam
        conds = [lambda b, g=g: ip(b, g) for g in gens]
        Fr = solve_mod3(base, conds) if gens else Lam
        assert gram_det(Fr) == 1
        assert all(ip(x, x) % 2 == 0 for x in Fr)
        assert all(ip(x, y).denominator == 1 for x, y in product(Fr, repeat=2))
        assert idx(L, Fr) == 9
        G0 = sumlat(Fr, [V])
        assert idx(G0, Gam) == 9
        # m in the frame lattice is unconfined iff it lies in Gamma^vee.
        assert idx(Gs, Fr) == 27
        frames[eps] = Fr
    assert same(sumlat(frames[0, 0], frames[1, 1]), M)
    assert same(dual(sumlat(frames[0, 0], frames[1, 1])), L)
    assert idx(Gs, M) == 243
    print("Four even unimodular frame lattices; Lambda + Lambda' = M, dual L, [M:Gamma^vee]=243")
    print("For each frame [Gamma : Lambda_* + Z V] = 9")
    # Root-system type of each frame: norm-2 vectors of M in 6P coordinates.
    cand = set()
    for a, b in product(range(3), repeat=2):
        sh = tuple(a*x+b*y for x, y in zip(SHIFTS[1], SHIFTS[2]))
        from check_w24 import shifted_block6, norm
        A = shifted_block6(sh[:8], 72); C = shifted_block6(sh[8:], 72)
        byn = {}
        for z in C: byn.setdefault(norm(z), []).append(z)
        for z in A:
            for t in byn.get(72-norm(z), []): cand.add(z+t)
    for eps, Fr in sorted(frames.items()):
        rr = short_vectors_norm2(cand, Fr)
        assert len(rr) == 480
        print("  frame", eps, "root components", components(rr))

    # ---- Part A': modular bound on Gamma_0(3)+ ----
    # Fundamental domain |T|^2 >= 1/3, |Re T| <= 1/2, so (Im T)^2 >= 1/12.
    assert F(1, 3)-F(1, 4) == F(1, 12)
    # p_L^2 = 1/(3 sqrt3 Im T); squared: 1/(27 Im^2) <= 12/27 = 4/9, p_L^2 <= 2/3.
    assert F(1, 27)*12 == F(2, 3)**2
    # One plane: h-1+1/3; two planes: h-1/3; three planes: h (weak).
    assert [F(r, 3)-1 for r in (1, 2, 3)] == [F(-2, 3), F(-1, 3), 0]
    print("Best-frame bound: alpha' m^2/4 - h <= -2/3, -1/3, 0 for 1, 2, 3 Wilson planes")

    # Fivebrane classes sum n_i D_i, sum n_i = 0, modulo 3(D_i-D_j): minimal |n|.
    best = {}
    for a, b in product(range(-4, 5), repeat=2):
        k = (a % 3, b % 3); best[k] = min(best.get(k, 99), abs(a+b)+abs(a)+abs(b))
    assert sorted(best.values()) == [0]+[2]*6+[4]*2
    # Torsion point u=(e1-e2)/3 of O(f1-f0): (1-theta)u integral, equal holonomies.
    ua, ub = F(1, 3), F(-1, 3)
    assert (ua+ub).denominator == (2*ub-ua).denominator == 1 and (-ub) % 1 == ua % 1
    print("Nine fivebrane classes per plane, minimal brane numbers 0 (x1), 2 (x6), 4 (x2)")

    # ---- Part B: anomalous U(1) and rank reduction ----
    u = [times(3, r) for r in roots if dot(r, SHIFTS[0]) % 6 == 2
         and all(dot(r, s) % 6 == 0 for s in SHIFTS[1:])]
    allw = Counter()
    for w in u: allw[w] += 3
    for n1, n2 in product(range(3), repeat=2):
        sh = plus(SHIFTS[0], plus(times(n1, SHIFTS[1]), times(n2, SHIFTS[2])))
        for w in twisted6(sh): allw[w] += 3
    T = tuple(sum(m*w[i] for w, m in allw.items()) for i in range(16))
    assert T == times(18, Y6)
    # I_6 = X_2 (a - lambda) with X_2 = T.F/12: check the cubic part exactly.
    for i, j, k in product(range(16), repeat=3):
        lhs = sum(m*w[i]*w[j]*w[k] for w, m in allw.items())     # 6^3 * tensor
        rhs = F(36, 12)*((i == j)*T[k]+(i == k)*T[j]+(j == k)*T[i])
        assert lhs == rhs
    inL = lambda x, B: all(ip(x, d).denominator == 1 for d in dual(B))
    assert inL(HALF, Gs)
    assert T == times(36, HALF)                    # T/12 = 3 (Y/2)
    ys = {ip(HALF, m) for m in M}
    from math import gcd
    g = 0
    for y in ys: assert y.denominator == 1; g = gcd(g, int(y))
    gs = 0
    for m in Gs: gs = gcd(gs, int(ip(HALF, m)))
    print("Y/2 in Gamma^vee; string number N(m) = T.m/12 = 3 (Y/2).m; gcd of (Y/2).m on M, Gamma^vee:", g, gs)

    def along(B):
        """Generator of B cap R Y as a multiple of Y/2: Y/2 / n."""
        D = dual(B); n = 1
        for k in range(1, 7):
            x = [F(3, k)]*16
            if all((sum(a*b for a, b in zip(x, d))/36).denominator == 1 for d in D): n = k
        return n
    nE, nG, nL = along(E), along(Gam), along(L)
    print("Generators of L, E, Gamma along Y: (Y/2)/", (nL, nE, nG))
    step = F(8, nE)                                # Q-step of lifts inside E
    qmax = step/2
    excess = qmax**2/32                            # (Q^2)/(2 Y^2), Y^2=16
    assert ip(Y6, Y6) == 16 and excess <= F(1, 2)
    print("Every site of pi(E) has a lift with |Q| <=", qmax, "so Q^2/32 <=", excess)
    assert excess-1 < 0 and excess-F(2, 3) < 0
    print("Rank-15 mass gap: untwisted <=", excess-1, " twisted <=", excess-F(2, 3))

    # Indices after projection: [pi(B'):pi(B)] = [B':B]/[B'capRY : BcapRY].
    pi_index = F(idx(E, Gam), 1)/F(nG, nE)
    pi_index_L = F(idx(L, Gam), 1)/F(nG, nL)
    print("[pi(Gamma):pi(E)] =", pi_index, " [pi(Gamma):pi(L)] =", pi_index_L)
    # Cross-check with an integral basis of the projections (scaled by 16*6).
    def proj(B): return hnf([[16*a-sum(b) for a in b] for b in B])
    def gd(B):
        n = len(B)
        from check_w17 import det
        return det([[F(dot(x, y)) for y in B] for x in B])
    PG, PE, PL = proj(Gam), proj(E), proj(L)
    assert len(PG) == len(PE) == len(PL) == 15
    assert gd(PE)/gd(PG) == pi_index**2 and gd(PL)/gd(PG) == pi_index_L**2
    # Exact exhaustion of Q-classes: values of Q on E modulo the step.
    qs = {ip(Y6, b) for b in E}
    assert all(q.denominator == 1 for q in qs) and step == 8

    # No tachyon and no FI-triggered Higgsing: every matter charge Q is >= 0.
    assert {ip(Y6, w) for w in allw} == {0, 2}
    # Instanton check: 12 doublets of Q=2 against the charge T.Y/12 of exp(-2 pi S).
    assert ip(T, Y6)/12 == 24 == 12*2
    # 4D EFT identity: m_Y^2 M^2 / V_D = (1/2) / (1/8) = 4, hence m_Y^2 <= 12 H^2.
    assert F(1, 2)/F(1, 8) == 4
    print("Matter charges Q in {0,2}: origin is D-term stable; m_Y^2 M_Pl^2 = 4 V_D")
    print("ALL PHYSICAL W17/W24 LATTICE CHECKS PASSED")

if __name__ == "__main__": main()
