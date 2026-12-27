#!/usr/bin/env python3
"""Numerical test of the size gap of a wrapped E8 fivebrane, in the dual M2-brane theory.

An M2-brane at an E8 singularity is described by the affine E8 quiver theory. On a
circle twisted by an R-symmetry rotation hbar its vacua solve 29 algebraic equations.
The holonomy u of the first E8 enters through q_i = exp(2 pi i alpha_i.u).
A vacuum that escapes to infinity is a brane that dissolves into gauge field.

    python3 audit_w17_dual.py          re-checks the stored output and recomputes three cases (about a minute)
    python3 audit_w17_dual.py --full   finds the vacua from scratch and prints the stored output (about 20 minutes, two processes)

Needs NumPy. The method shares nothing with check_w17_torsion.py or check_w17_dual.py
except the holonomy vectors.
"""
import sys, itertools, multiprocessing
import numpy as np

OUT = 'w17-e8-vacua-output.txt'
DIM = [1, 2, 3, 4, 5, 6, 4, 2, 3]                       # node 0 is the affine node
EDGE = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (5, 8)]
OFF = np.cumsum([0] + DIM); N = int(OFF[-1])
NODE = np.concatenate([[i] * d for i, d in enumerate(DIM)])
ADJ = np.zeros((9, 9), int)
for a, b in EDGE: ADJ[a, b] = ADJ[b, a] = 1
SAME = (NODE[:, None] == NODE[None, :]) & ~np.eye(N, dtype=bool)
BIF = ADJ[NODE][:, NODE].astype(bool)
PAIR = np.array([(a, b) for a in range(N) for b in range(a) if SAME[a, b]]).T
H = 0.5                                                 # simple roots in quiver order
ALPHA = np.array([[0,0,0,0,0,-1,1,0], [0,0,0,0,-1,1,0,0], [0,0,0,-1,1,0,0,0], [0,0,-1,1,0,0,0,0],
                  [0,-1,1,0,0,0,0,0], [-1,1,0,0,0,0,0,0], [H,-H,-H,-H,-H,-H,-H,H], [1,1,0,0,0,0,0,0]])
CARTAN = np.round(ALPHA @ ALPHA.T).astype(int)
assert (CARTAN == 2 * np.eye(8, dtype=int) - ADJ[1:, 1:]).all()
LOGW = 2j * np.pi / 3
V = np.array([1, -1, 0, 0, 0, 0, 0, 0]) / 3
W = np.array([0, 0, 1, 1, 2, 0, 0, 0]) / 3
v = np.array([-11, -9, -13, 7, 3, 1, 9, 1]) / 10
CASES = [('wall 2', 0 * V)] + [('wall 1, example, f=%d' % f, v + f * W) for f in range(3)] \
      + [('wall 1, a=0, f=%d' % f, V + f * W) for f in range(3)]
STEPS = ((0.5, 0.35), (0.4, 0.1), (0.12, 0.05), (0.03, 0.015), (6e-3, 4e-3), (1.2e-3, 8e-4), (1.2e-4, 8e-5), (1.2e-5, 8e-6))

def system(x, P):
    """log of the vacuum equations and the Jacobian in log x; P = (log q_1..8, log hbar)"""
    q = np.ones(9, complex); q[1:] = np.exp(P[:8]); h = np.exp(P[8]); k = np.exp(P[8] / 2)
    X = x[:, None]; Y = x[None, :]
    with np.errstate(all='ignore'):
        F = q[NODE] * np.where(SAME, (h*X - Y) / (X - h*Y), 1).prod(1) * np.where(BIF, (k*Y - X) / (k*X - Y), 1).prod(1)
        J = np.where(SAME, -Y/(h*X - Y) + h*Y/(X - h*Y), 0) + np.where(BIF, k*Y/(k*Y - X) + Y/(k*X - Y), 0)
        d = np.where(SAME, h*X/(h*X - Y) - X/(X - h*Y), 0) + np.where(BIF, -X/(k*Y - X) - k*X/(k*X - Y), 0)
    J[np.arange(N), np.arange(N)] = d.sum(1)
    return np.log(F)[1:], J[1:, 1:]

def separation(x): return np.abs(x[PAIR[0]] / x[PAIR[1]] - 1).min()
def position(x): return np.array([np.log(np.abs(x[OFF[i]:OFF[i+1]])).sum() for i in range(1, 9)])
def invariant(x): return np.array([x[OFF[i]:OFF[i+1]].prod() for i in range(1, 9)])
def same(a, b): return np.abs(np.log(invariant(a) / invariant(b))).max() < 1e-5

def newton(x, P, it=6):
    for _ in range(it):
        r, J = system(x, P)
        if not np.all(np.isfinite(r)): return x, np.inf
        d = np.linalg.solve(J, -r); x = x.copy()
        if np.abs(d).max() > 1: return x, np.inf
        x[1:] *= np.exp(d)
        if np.abs(d).max() < 1e-11: break
    return x, np.abs(system(x, P)[0]).max()

def track(x, P0, P1):
    """follow a vacuum along a straight path; None if the step size underflows"""
    t, h, good, dP = 0.0, 0.02, 0, P1 - P0
    for _ in range(20000):
        if t >= 1: return x
        h = min(h, 1 - t)
        if h < 1e-9: return None
        P = P0 + dP * t; r, J = system(x, P); e = 1e-7 if t + 1e-7 <= 1 else -1e-7
        try: step = h * np.linalg.solve(J, -(system(x, P + dP * e)[0] - r) / e)
        except np.linalg.LinAlgError: return None
        s = min(separation(x), 1)
        if np.abs(step).max() > 0.15 * s: h *= 0.5; continue
        y = x.copy(); y[1:] *= np.exp(step)
        try: z, err = newton(y, P0 + dP * (t + h))
        except np.linalg.LinAlgError: err = np.inf
        if err < 1e-8 and np.abs(np.log(z[1:] / y[1:])).max() < 0.004 * s and separation(z) > 1e-7:
            x = z; t += h; good += 1
            if good >= 3: h *= 1.7; good = 0
        else: h *= 0.5; good = 0
    return None

def weights():
    """degrees of the tautological bundles at the fixed points of the scalar action (McKay recursion)"""
    D = 40; m = np.zeros((9, D), int); m[0, 0] = 1
    for d in range(1, D):
        for i in range(9): m[i, d] = ADJ[i] @ m[:, d-1] - (m[i, d-2] if d > 1 else 0)
    for s in (12, 20): m = m - np.concatenate([np.zeros((9, s), int), m[:, :-s]], 1)
    E = [[d for d in range(31) for _ in range(m[i, d])] for i in range(9)]
    low = [[0]] + [[d for d in E[i] if d < 15] + ([15] if i == 5 else []) for i in range(1, 9)]
    assert [len(c) for c in low] == DIM
    conf = [low]
    for arm in ([8], [6, 7], [4, 3, 2, 1]):
        cur = low
        for j, nd in enumerate(arm, 1):
            cur = [list(c) for c in cur]; cur[nd].remove(15 - j); cur[nd].append(15 + j); assert 15 + j in E[nd]; conf.append(cur)
    return [np.concatenate(c) for c in conf]

def find(rng, log):
    """all vacua at one base point: start near each fixed point, then close loops in q"""
    lh = LOGW + 0.35 + 0.15j; base = np.concatenate([0.15*rng.normal(size=8) + 1j*rng.uniform(-np.pi, np.pi, 8), [lh]]); sols = []
    def add(x):
        if x is None or separation(x) < 1e-6 or any(same(x, s) for s in sols): return False
        sols.append(x); return True
    conf = weights()
    for deg in conf:
        for _ in range(400):
            x = np.exp(-deg*lh/2 + rng.choice([0.03, 0.1, 0.2, 0.35]) * (rng.normal(size=N) + 1j*rng.normal(size=N))); x /= x[0]
            lq = -rng.uniform(1, 4) + 0.5*(rng.normal(size=8) + 1j*rng.normal(size=8)); ok = False
            for _ in range(120):                         # solve for x and q together, least norm
                r, J = system(x, np.append(lq, lh))
                if not np.all(np.isfinite(r)): break
                M = np.zeros((N-1, N+7), complex); M[:, :N-1] = J; M[np.arange(N-1), N-1 + NODE[1:] - 1] = 1
                d = np.linalg.lstsq(M, -r, rcond=None)[0]; s = min(1, 0.25 / np.abs(d).max())
                x = x.copy(); x[1:] *= np.exp(s*d[:N-1]); lq = lq + s*d[N-1:]
                if np.abs(d).max() < 1e-11: ok = True; break
            if ok and separation(x) > 1e-3 and np.abs(lq).max() < 25: break
        add(track(x, np.append(lq, lh), base))
    log('%d fixed points of the scalar action, %d vacua reached directly' % (len(conf), len(sols)))
    loops = last = 0
    while loops < last + 120:
        p = [base.copy(), base.copy(), base.copy()]
        for c in p[:2]: c[:8] += 0.8*(rng.normal(size=8) + 1j*rng.normal(size=8))
        p[2][:8] += 2j*np.pi*rng.integers(-1, 2, 8); x = sols[rng.integers(len(sols))]; at = base; loops += 1
        for c in p:
            x = track(x, at, c); at = c
            if x is None: break
        if add(x): last = loops
    log('%d vacua after %d closed loops, the last new one at loop %d' % (len(sols), loops, last))
    return base, sols

def approach(base, sols, a, seed, steps=STEPS):
    """follow every vacuum to angles a = alpha.u and hbar = omega; positions at each step"""
    rng = np.random.default_rng(seed); r = rng.normal(size=8) + 1j*rng.normal(size=8); r /= np.abs(r).mean(); ph = np.exp(1j*rng.uniform(-1.2, 1.2))
    out = []
    for x in sols:
        p = base; h = []
        for e, eta in steps:
            q = np.append(2j*np.pi*(a - np.round(a)) + e*r, LOGW + eta*ph); x = track(x, p, q)
            if x is None: break
            p = q; h.append(position(x))
        out.append(h)
    return out

def spread(A, B, n):
    A = [h[-1] for h in A if len(h) == n]; B = [h[-1] for h in B if len(h) == n]
    d = lambda S, T: max(min(np.abs(s - t).max() for t in T) for s in S)
    return max(d(A, B), d(B, A))

def roots():
    R = {tuple(int(z) for z in r) for r in np.eye(8, dtype=int)}; new = set(R)
    while new:
        nx = set()
        for b in new:
            for i in range(8):
                g = list(b); g[i] -= int(np.dot(b, CARTAN[i]))
                if min(g) >= 0 and tuple(g) not in R: nx.add(tuple(g))
        R |= nx; new = nx
    return sorted(R, key=lambda b: (sum(b), b))

def angles(b, c, R, rng, gap=0.03):
    """angles with b.a = c and every other root well away from +-1/3"""
    G = np.array([g for g in R if g != b]); best = (0, None)
    for _ in range(200000):
        a = rng.uniform(-.5, .5, 8); i = int(np.argmax(b)); a[i] += (c - np.dot(b, a)) / b[i]
        z = G @ a; m = min(np.abs(z + s/3 - np.round(z + s/3)).min() for s in (1, -1))
        if m > best[0]: best = (m, a)
        if m > gap: break
    return best

def holonomy(base, sols, name, u, log, steps=STEPS, seeds=(1, 2, 3)):
    A = [approach(base, sols, ALPHA @ u, s, steps) for s in seeds]; n = len(steps)
    lost = sum(len(h) < n for a in A for h in a); sp = max(spread(a, b, n) for a, b in itertools.combinations(A, 2))
    far = max(np.abs(h[-1]).max() for a in A for h in a)
    log('%-24s farthest position %6.2f   disagreement between directions %8.4f   tracks lost %d' % (name, far, sp, lost)); return sp, lost

def single(base, sols, b, c, R, rng, log, steps=STEPS):
    """growth of each position per unit of log distance, at the last step reached. Tracking stops early when
    gauge variables of one node merge in the limit; the position itself is then already converged."""
    m, a = angles(b, c, R, rng); A = approach(base, sols, a, int(rng.integers(10**6)), steps); assert all(len(h) > 5 for h in A)
    g = sorted((np.abs(h[-1] - h[-2]).max() / np.log(steps[len(h)-2][0] / steps[len(h)-1][0]) for h in A), reverse=True)
    log('root of height %2d, beta.u = %6.3f   growth rates %s   stopped early %d' % (sum(b), c, ' '.join('%5.2f' % z for z in g), sum(len(h) < len(steps) for h in A))); return g

def task(t):
    base, sols, kind, arg = t; line = []
    if kind == 'u': holonomy(base, sols, arg[0], arg[1], line.append)
    else: R = roots(); assert len(R) == 120; single(base, sols, R[arg[0]], arg[1], R, np.random.default_rng(1000 + arg[2]), line.append)
    return line[0]

def full():
    log = lambda s: (print(s), sys.stdout.flush()); rng = np.random.default_rng(2026)
    log('Vacua of an M2-brane at an E8 singularity on a twisted circle. Affine E8 quiver, 29 unknowns.\n')
    base, sols = find(rng, log)
    log('\nBase point: real and imaginary parts of log q_1..q_8, log hbar'); log(' '.join('%.17g %.17g' % (z.real, z.imag) for z in base))
    log('Vacua at the base point: real and imaginary parts of the 30 variables')
    for x in sols: log('vac ' + ' '.join('%.17g %.17g' % (z.real, z.imag) for z in x))
    log('\nApproach to each holonomy from three directions, hbar -> omega. A vacuum set that stays finite has')
    log('limits that do not depend on the direction.')
    grid = [(i, c) for i in (0, 25, 60, 119) for c in (0, 0.5, 1/3, -1/3)]
    with multiprocessing.Pool(2) as pool:
        for line in pool.imap(task, [(base, sols, 'u', c) for c in CASES]): log(line)
        log('\nOne root at a time. Growth of the position per unit of log distance: 0 means it stays finite.')
        for line in pool.imap(task, [(base, sols, 'r', (i, c, n)) for n, (i, c) in enumerate(grid)]): log(line)

def spin16(y):
    """independent count: Sp(1) with 8 flavours, an M2 at a D8 singularity, at hbar = omega exactly"""
    z = np.exp(LOGW); h = np.exp(LOGW / 2); A = B = np.array([1 + 0j])
    for a in y:
        for b in (a, 1/a): A = np.polymul(A, [-1, h*b]); B = np.polymul(B, [h*b, -1])
    A = np.polymul(A, np.polymul([-z, 0, 1], [-z, 0, 1])); B = np.polymul(B, np.polymul([1, 0, -z], [1, 0, -z])); P = A - B
    while abs(P[0]) < 1e-9 * abs(P).max(): P = P[1:]
    r = np.roots(P); return sum(min(abs(x-1), abs(x+1)) > 1e-5 and 1e-6 < abs(x) < 1e6 for x in r) / 2

def quick():
    text = open(OUT, encoding='utf-8').read().splitlines(); num = lambda s: np.array(s, float).view(complex)
    base = num(text[next(i for i, l in enumerate(text) if l.startswith('Base point')) + 1].split()); sols = [num(l.split()[1:]) for l in text if l.startswith('vac ')]
    assert len(sols) == 9 and len(base) == 9
    for x in sols: assert np.abs(system(x, base)[0]).max() < 1e-9 and separation(x) > 1e-3
    assert not any(same(a, b) for a, b in itertools.combinations(sols, 2))
    # stored results
    H = {l[:24].strip(): float(l.split('directions')[1].split()[0]) for l in text if 'disagreement' in l}; L = {l[:24].strip(): int(l.split()[-1]) for l in text if 'disagreement' in l}
    assert len(H) == 7
    for k in H: assert (H[k] < 0.05 and L[k] == 0) if 'a=0' not in k else (H[k] > 1 or L[k] > 0), k
    G = [l for l in text if l.startswith('root of height')]; assert len(G) == 16
    for l in G:
        g = [float(z) for z in l.split('growth rates')[1].split('stopped')[0].split()]; res = '0.333' in l
        assert (g[0] > 0.9 and abs(g[0] - round(g[0])) < 0.1 and g[1] < 0.1) if res else g[0] < 0.1, l
    # recompute wall 2, one fibre of the example and one at a=0, with new directions and fewer steps
    s = STEPS[:7]
    for name, u in (CASES[0], CASES[3], CASES[5]):
        sp, lost = holonomy(base, sols, name, u, lambda t: None, s, seeds=(11, 12)); assert (sp < 0.3 and lost == 0) if 'a=0' not in name else sp > 1 or lost, (name, sp)
    rng = np.random.default_rng(4); assert all(spin16(np.exp(2j*np.pi*rng.random(8))) == 8 for _ in range(20))
    print('E8 vacua: 9 at the base point; finite at wall 2 and at the example, not at a=0; one escapes at beta.u=+-1/3, none at 0 or 1/2')

if __name__ == '__main__': full() if '--full' in sys.argv else quick()
