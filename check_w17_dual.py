#!/usr/bin/env python3
"""Exact checks for the M-theory side of W17 (standard library only).

1. Vacua of one wrapped fivebrane: fixed points of an order-three automorphism of K3,
   counted by explicit resolution and by the two Lefschetz formulas.
2. Torsion flux on closed seven-manifolds: cup products, linking forms and the matching of
   fractional electric charges with confined monopoles, for the two examples and for random data.
3. Geometry of the flux tube: shortest torsion one-cycles, tension, tunnelling exponent.
4. The dual fundamental-string spectrum of the flat example.
"""
import itertools, math, random
from fractions import Fraction as F

# ---------------------------------------------------------------- integer linear algebra
def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def eye(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def smith(A):
    """U A V = D diagonal with U, V unimodular"""
    A = [r[:] for r in A]; m, n = len(A), len(A[0]); U, V = eye(m), eye(n); t = 0
    while t < min(m, n):
        c = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not c: break
        _, i, j = min(c); A[t], A[i] = A[i], A[t]; U[t], U[i] = U[i], U[t]
        for M in (A, V):
            for r in M: r[t], r[j] = r[j], r[t]
        p = A[t][t]; clean = True
        for i in range(t+1, m):
            q = A[i][t] // p; A[i] = [a - q*b for a, b in zip(A[i], A[t])]; U[i] = [a - q*b for a, b in zip(U[i], U[t])]; clean &= not A[i][t]
        for j in range(t+1, n):
            q = A[t][j] // p
            for M in (A, V):
                for r in M: r[j] -= q*r[t]
            clean &= not A[t][j]
        if not clean: continue
        bad = next((i for i in range(t+1, m) if any(x % p for x in A[i][t+1:])), None)
        if bad is not None: A[t] = [a+b for a, b in zip(A[t], A[bad])]; U[t] = [a+b for a, b in zip(U[t], U[bad])]; continue
        t += 1
    return U, A, V
def inverse(U):
    n = len(U); M = [[F(x) for x in r] + [F(int(i == j)) for j in range(n)] for i, r in enumerate(U)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c]); M[c], M[p] = M[p], M[c]; M[c] = [x / M[c][c] for x in M[c]]
        for i in range(n):
            if i != c and M[i][c]: M[i] = [a - M[i][c]*b for a, b in zip(M[i], M[c])]
    return [[int(x) for x in r[n:]] for r in M]
class Coker:
    """cokernel of phi-1 acting on columns, with its torsion subgroup"""
    def __init__(s, phi):
        s.n = len(phi); s.A = [[phi[i][j] - int(i == j) for j in range(s.n)] for i in range(s.n)]
        s.U, D, s.V = smith(s.A); s.d = [D[i][i] for i in range(s.n)]; s.tor = [i for i in range(s.n) if abs(s.d[i]) > 1]
    def cls(s, x):
        w = [sum(a*b for a, b in zip(r, x)) for r in s.U]; assert all(w[i] == 0 for i in range(s.n) if s.d[i] == 0), 'not torsion'
        return tuple(w[i] % abs(s.d[i]) for i in s.tor)
    def gens(s): Ui = inverse(s.U); return [[r[i] for r in Ui] for i in s.tor]
    def primitive(s, x, k):
        """theta with (phi-1) theta = k x"""
        w = [k*sum(a*b for a, b in zip(r, x)) for r in s.U]; assert all(w[i] == 0 if s.d[i] == 0 else w[i] % s.d[i] == 0 for i in range(s.n))
        y = [0 if s.d[i] == 0 else w[i] // s.d[i] for i in range(s.n)]; return [sum(a*b for a, b in zip(r, y)) for r in s.V]
    def kernel(s): return [[r[j] for r in s.V] for j in range(s.n) if s.d[j] == 0]

# ---------------------------------------------------------------- 1. fixed points on K3
rot = [[0, -1], [1, -1]]; assert mul(rot, mul(rot, rot)) == eye(2)
dual = [list(c) for c in zip(*inverse(rot))]
tr = 18 + rot[0][0] + rot[1][1] + dual[0][0] + dual[1][1]           # trace on H^2(K3): U+E8+E8 fixed, U+U rotated
euler = 2 + tr                                                      # topological Lefschetz
# holomorphic Lefschetz: a fixed point with weights (w^2,w^2) contributes -w/3, a fixed curve (1-g) w/3, total 1+w^2 = -w
points = F(euler + 6, 3); curves = points - 3                       # n + 2S = euler, n - S = 3
assert (euler, points, curves) == (18, 8, 5)
def resolution(arms, order=3):
    """scalar action on the resolution of C^2/Gamma: the k-th curve of an arm has tangent weights +-k"""
    spheres = 1 + sum(k % order == 0 for p in arms for k in range(1, p)); ends = sum(p % order == 0 for p in arms)
    isolated = sum((k-1) % order != 0 and k % order != 0 for p in arms for k in range(1, p+1)); return spheres, isolated, ends
sph, iso, ends = resolution((2, 3, 5)); assert (sph, iso, ends) == (2, 4, 1) and 2*sph + iso + ends == 9
genus = 4 // 2 - 1                                                  # X=0 is y^2 = t^5(t-t1)(t-t2): branched over 0, oo, t1, t2
assert 2*iso == points and 1 + (1 - genus) + 2*sph == curves        # zero section, X=0, two spheres at each wall
assert 2*sph + iso == 8                                             # extra vacua at each wall
print('fixed points of the automorphism: zero section, a genus-one curve, and 2 spheres + 4 points at each wall; Euler number', euler)

# vacuum equation at a collapsed curve, (t s-b1)(t s-b2) = z (s-t b1)(s-t b2), t^2 = w: escape iff z = w^{+-1}
rnd = random.Random(7); w = complex(-0.5, math.sqrt(3)/2); th = complex(0.5, math.sqrt(3)/2); assert abs(th*th - w) < 1e-15
for _ in range(200):
    b1, b2, z, s = [complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(4)]
    lhs = (th*s-b1)*(th*s-b2) - z*(s-th*b1)*(s-th*b2)
    assert abs(lhs - ((w-z)*s*s - th*(1-z)*(b1+b2)*s + b1*b2*(1-w*z))) < 1e-9*(1+abs(lhs))

# ---------------------------------------------------------------- 2. torsion flux
def exterior(phi, k):
    S = list(itertools.combinations(range(len(phi)), k))
    def det(M): return 1 if not M else sum((-1)**j * M[0][j] * det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)) if M[0][j])
    return S, [[det([[phi[i][j] for j in J] for i in I]) for J in S] for I in S]
def wedge(a, b):
    """products of forms given as {index tuple: coefficient}"""
    r = {}
    for I, x in a.items():
        for J, y in b.items():
            if set(I) & set(J): continue
            K = I + J; sg = (-1)**sum(K[p] > K[q] for p in range(len(K)) for q in range(p+1, len(K))); K = tuple(sorted(K)); r[K] = r.get(K, 0) + sg*x*y
    return {k: v for k, v in r.items() if v}
class Torus:
    """mapping torus of T^6; a torsion class of degree k is ds^beta with beta in H^{k-1}(T^6)"""
    def __init__(s, phi):
        s.S = {}; s.C = {}
        for k in (1, 2, 3, 5): s.S[k], M = exterior(phi, k); s.C[k] = Coker(M)
    def vec(s, a, k): return [a.get(I, 0) for I in s.S[k]]
    def form(s, x, k): return {I: c for I, c in zip(s.S[k], x) if c}
    def cls(s, a, k): return s.C[k].cls(s.vec(a, k))
    def link(s, a, k, b): return F(wedge(s.form(s.C[k].primitive(s.vec(a, k), 3), k), b).get(tuple(range(6)), 0), 3) % 1
def block(*B):
    n = sum(map(len, B)); M = [[0]*n for _ in range(n)]; o = 0
    for b in B:
        for i, r in enumerate(b): M[o+i][o:o+len(b)] = r
        o += len(b)
    return M
# Flat example. T^6 = T_a x T_b x T_1 with coordinates (0,1),(2,3),(4,5); g rotates T_a and T_1 oppositely
Y = Torus(block(mul(rot, rot), eye(2), rot)); xi = {(2, 3, 4): 1}; Ta, Tb, T1, e = {(0, 1): 1}, {(2, 3): 1}, {(4, 5): 1}, {(4,): 1}
size = lambda C: math.prod(abs(C.d[i]) for i in C.tor)
assert [size(Y.C[k]) for k in (1, 3, 5)] == [9, 81, 9]
assert Y.cls(xi, 3) != (0,)*4 and all(3*c % 3 == 0 for c in Y.cls(xi, 3)) and Y.link(xi, 3, xi) == 0       # order three, no external flux
prod = lambda o: Y.cls(wedge(xi, o), 5)
assert prod(Ta) != (0, 0) and prod(Tb) == prod(T1) == (0, 0)
image = {prod(Y.form([sum(c*x for c, x in zip(cs, col)) for col in zip(*Y.C[2].kernel())], 2)) for cs in itertools.product(range(3), repeat=len(Y.C[2].kernel()))}
assert len(image) == 9                                              # index nine; products with torsion classes vanish since ds^ds = 0
mixed = [f for f in (Y.form(list(k), 2) for k in Y.C[2].kernel()) if any(i in (0, 1) and j in (4, 5) for i, j in f)]
ea = {(0,): 1}; assert mixed and any(Y.link(xi, 3, wedge(f, ea)) for f in mixed) and Y.link(xi, 3, wedge(Ta, ea)) == 0   # the other factor Z_3: mixed two-forms on T_a x T_1
charge = Y.link(xi, 3, wedge(Ta, e)); assert charge in (F(1, 3), F(2, 3)) and Y.link(xi, 3, wedge(Tb, e)) == Y.link(xi, 3, wedge(T1, e)) == 0
assert (Y.link(e, 1, wedge(xi, Ta)) - charge) % 1 in (0, (-2*charge) % 1)     # the same number seen from the monopole, up to orientation
print('flat example: torsion orders 9, 81, 9; index 9; fractional charge', charge, 'under the two-form of T_a; no external flux')

# K3 example: classes w x e with w in U+E8+E8; products and linking reduce to w.m and w.w
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
E8 = [tuple(F(s if k == i else t if k == j else 0) for k in range(8)) for i, j in itertools.combinations(range(8), 2) for s in (1, -1) for t in (1, -1)]
E8 += [tuple(F(s, 2) for s in S) for S in itertools.product((1, -1), repeat=8) if math.prod(S) == 1]; assert len(E8) == 240
D3 = Coker(rot); assert size(D3) == 3                               # H_1 of the flat three-manifold (T_1 x R)/g has torsion Z_3
def link3(a, b): t = D3.primitive(list(a), 3); return F(t[0]*b[1] - t[1]*b[0], 3) % 1
lk = link3((1, 0), (1, 0)); assert lk in (F(1, 3), F(2, 3))
wv = (0, 0, 1, 1, 2, 0, 0, 0); assert dot(wv, wv) == 6 and dot(wv, wv) * lk % 1 == 0                      # no external flux
assert {int(dot(wv, b)) % 3 for b in E8} == {0, 1, 2}                                                     # index three, confined roots exist
assert all((dot(b, b) * lk % 1 == 0) == (dot(b, b) % 6 == 0) for b in E8 + [wv])                          # same as level matching 3W^2 even
frac = lambda b: dot(wv, b) * lk % 1; assert {frac(b) for b in E8} == {F(0), F(1, 3), F(2, 3)}
print('K3 example: w^2 = 6, index 3, %d of 240 roots give confined monopoles' % sum(frac(b) != 0 for b in E8))

# Theorem 1 for random finite data: T2, T6 = dual of T2, B: Z^b + T2 -> T6 symmetric on T2
def group(orders): return list(itertools.product(*map(range, orders)))
nontrivial = 0
for trial in range(300):
    orders = [rnd.choice((3, 3, 5, 7, 9)) for _ in range(rnd.choice((1, 1, 2, 2, 3)))]; b = rnd.choice((1, 2, 3)); T = group(orders); r = len(orders)
    if len(T) > 250: continue
    # pairing T6 x T2 -> Q/Z: T6 identified with characters c -> sum c_i t_i / o_i
    pair = lambda c, t: sum(F(x*y, o) for x, y, o in zip(c, t, orders)) % 1
    S = [[None]*r for _ in range(r)]
    for i in range(r):
        for j in range(i, r): g = math.gcd(orders[i], orders[j]); S[i][j] = S[j][i] = F(rnd.choice((0, 0, 1, 2))*rnd.randrange(g), g)
    on_tor = lambda t: tuple(int(sum(S[i][j]*t[j] for j in range(r)) * orders[i]) % orders[i] for i in range(r))
    assert all(pair(on_tor(s), t) == pair(on_tor(t), s) for s, t in (rnd.choices(T, k=2) for _ in range(5)))
    free = [tuple(rnd.randrange(o) * rnd.choice((0, 1, 1)) for o in orders) for _ in range(b)]
    add = lambda *c: tuple(sum(x) % o for x, o in zip(zip(*c), orders))
    B = lambda m, t: add(on_tor(t), *[tuple(k*x for x in f) for k, f in zip(m, free)])
    zero = (0,)*r; K = [t for t in T if on_tor(t) == zero]; IT = {on_tor(t) for t in T}; ex = math.lcm(*orders)
    IH = {B(m, t) for m in itertools.product(range(ex), repeat=b) for t in T} if ex**b*len(T) < 40000 else None
    if IH is None: continue
    electric = {tuple(pair(f, t) for f in free) for t in K}                       # fractional charges of unattached five-branes
    unconf = {m for m in itertools.product(range(ex), repeat=b) if B(m, zero) in IT}
    dualset = {m for m in itertools.product(range(ex), repeat=b) if all(sum(k*q for k, q in zip(m, qv)) % 1 == 0 for qv in electric)}
    assert unconf == dualset and len(electric) == len(IH) // len(IT) == ex**b // len(unconf); nontrivial += len(electric) > 1
assert nontrivial > 50; print('charge lattices are dual in', nontrivial, 'random cases with fractional charges')

# ---------------------------------------------------------------- 3. geometry of the tube
def loops(R, l, bound=3):
    """closed geodesics of (T_1 x R)/g: (winding, torsion class, length)"""
    out = []
    for n in range(-bound, bound+1):
        for a, b in itertools.product(range(-2, 3), repeat=2):
            lam = 2*math.pi*R*math.sqrt(a*a - a*b + b*b); c = (a + b) % 3
            if (n, a, b) != (0, 0, 0): out.append((n, c, math.hypot(n*l, lam) if n % 3 == 0 else abs(n)*l))
    return out
for R, l in ((1, 0.5), (1, 2.0), (1, 3.1), (1, 3.2), (1, 7.0), (2, 5.0)):
    L = {}
    for n, c, x in loops(R, l): L[n, c] = min(x, L.get((n, c), 9e9))
    best = min([L[0, 1]] + [L[n, c] + L[-n, (1-c) % 3] for n in (1, 2, 3) for c in range(3)] + [L[n, c] + L[m, d] + L[-n-m, (1-c-d) % 3]
               for n in (-2, -1, 1, 2) for m in (-2, -1, 1, 2) if abs(n+m) <= 3 for c in range(3) for d in range(3) if (-n-m, (1-c-d) % 3) in L])
    assert abs(best - min(2*l, 2*math.pi*R)) < 1e-12
lp = 1.0; T2 = 2*math.pi/(2*math.pi*lp)**3; T5 = 2*math.pi/(2*math.pi*lp)**6; k11 = (2*math.pi*lp)**9/(4*math.pi)          # kappa^2, not 2 kappa^2
assert abs(2*k11*T2*T5/(2*math.pi) - 1) < 1e-12 and abs(T5*2*math.pi/T2**2 - 1) < 1e-12
for R, l, Va, Vb in ((9., 11., 300., 500.), (20., 90., 700., 400.)):
    A1 = 2*math.sqrt(3)*(math.pi*R)**2; vol = Va*Vb*A1*l; length = min(2*l, 2*math.pi*R); T = T2*length; k4 = k11/vol
    m = T5*Va*Vb*2*math.pi*R; assert abs(m*k4*T/(math.pi*(Va*Vb*2*math.pi*R)*length/vol) - 1) < 1e-12                     # m kappa^2 T = pi v' lambda / vol
    ratio = m*k4*T/(2*math.pi/(3*l)); assert abs(ratio - min(math.sqrt(3)*l/(math.pi*R), math.sqrt(3))) < 1e-12
    Thet = T5*Va*Vb; assert length != 2*l or abs(k4*T*A1*Thet/(2*math.pi) - 1) < 1e-12                                     # (2 pi)^2 alpha'/A_1 with alpha' = 1/(2 pi T_het)
    M = T5*Vb*A1*l; assert abs(math.pi*M*M/T / (T2**3*(Vb*A1*l)**2/(4*math.pi*length)) - 1) < 1e-12
print('shortest torsion one-cycle min(2l, 2 pi R); tension agrees with the heterotic formula; exponent T2^3 v^2/(4 pi length)')

# ---------------------------------------------------------------- 4. dual string of the flat example
# type II string on a flat six-manifold: winding n in Z/3 on a circle of length L; n not integral forces winding lam on T_1
for R, L, T in ((1.3, 2.0, 1.0), (0.4, 5.0, 0.7), (2.0, 0.6, 0.3)):
    ap = 1/(2*math.pi*T); g = 2/(math.sqrt(3)*R)
    for n3 in range(-9, 10):
        ext = (n3/3*L*T)**2; low = 9e9
        for a, b in itertools.product(range(-3, 4), repeat=2):
            if (a + b - n3) % 3: continue                           # winding class on T_1 fixes n mod 1
            lx, ly = 2*math.pi*R*(a - b/2), 2*math.pi*R*b*math.sqrt(3)/2
            for c, d in itertools.product(range(-4, 5), repeat=2):  # momentum on T_1: dual hexagonal lattice
                kx, ky = c/R, (c + 2*d)/(R*math.sqrt(3))
                left = ext + (kx + T*lx)**2 + (ky + T*ly)**2; right = ext + (kx - T*lx)**2 + (ky - T*ly)**2
                diff = (left - right)*ap/4; assert abs(diff - round(diff)) < 1e-6; low = min(low, max(left, right))      # N_R - N_L integral
        assert (abs(low - ext) < 1e-9) if n3 % 3 == 0 else low >= ext + (2*math.pi*R*T)**2 - 1e-9
print('dual string: every fractional winding is subextremal, every integral winding saturates the bound')
