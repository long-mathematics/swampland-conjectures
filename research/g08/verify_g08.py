#!/usr/bin/env python3
"""Checks for papers/marked-moduli.pdf (catalog entry G08).  Needs sympy.

1. The 14 hypergeometric groups <R, T> in Sp(4, Z): characteristic polynomials, order of R modulo +-1.
2. For the 7 arithmetic groups a word g with <v, g v> = 0 and g v != +-v; then [T, g T g^-1] = 1 in Sp(4, Z),
   while the same word is a nontrivial reduced word in Z * Z_k.  For the 7 thin groups no such word is found.
3. Sextic in P(1,1,1,1,2): chi = 0 but an 8-dimensional Hom*(O, Phi^3 O).
"""
import itertools
import sympy as sp

N = 4
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(N)) for j in range(N)) for i in range(N))
def app(A, v): return tuple(sum(A[i][k]*v[k] for k in range(N)) for i in range(N))
I4 = tuple(tuple(int(i == j) for j in range(N)) for i in range(N))
J = ((0, 0, 1, 0), (0, 0, 0, 1), (-1, 0, 0, 0), (0, -1, 0, 0))
def pair(a, b): return sum(a[i]*J[i][j]*b[j] for i in range(N) for j in range(N))
def neg(A): return tuple(tuple(-x for x in r) for r in A)
def tr(A): return tuple(zip(*A))
def inv(A): return neg(mul(J, mul(tr(A), J)))          # symplectic inverse, J^-1 = -J
def T(a): return tuple(tuple(I4[i][j] + (a if (i, j) == (1, 3) else 0) for j in range(N)) for i in range(N))
def power(A, n):
    B = I4; C = A if n >= 0 else inv(A)
    for _ in range(abs(n)): B = mul(B, C)
    return B
v = (0, 1, 0, 0)

x = sp.symbols('x')
CASES = [  # exponents, (d, k), complete intersection, arithmetic?, word g = R^b1 T^a1 R^b2 ... (None: thin)
    ('1/5 2/5 3/5 4/5', (5, 5), 'X_5', None), ('1/8 3/8 5/8 7/8', (2, 4), 'X_8', None),
    ('1/12 5/12 7/12 11/12', (1, 4), 'X_{2,12}', None), ('1/2 1/2 1/2 1/2', (16, 8), 'X_{2,2,2,2}', None),
    ('1/3 1/2 1/2 2/3', (12, 7), 'X_{2,2,3}', None), ('1/4 1/2 1/2 3/4', (8, 6), 'X_{2,4}', None),
    ('1/6 1/2 1/2 5/6', (4, 5), 'X_{2,6}', None),
    ('1/4 1/3 2/3 3/4', (6, 5), 'X_{3,4}', 1), ('1/6 1/4 3/4 5/6', (2, 3), 'X_{4,6}', 1),
    ('1/6 1/3 2/3 5/6', (3, 4), 'X_6', 1), ('1/10 3/10 7/10 9/10', (1, 3), 'X_10', 1),
    ('1/6 1/6 5/6 5/6', (1, 2), 'X_{6,6}', 1), ('1/4 1/4 3/4 3/4', (4, 4), 'X_{4,4}', 1),
    ('1/3 1/3 2/3 2/3', (9, 6), 'X_{3,3}', 1)]

def search(R, order, depth, bmax, amax):
    """shortest reduced word g = R^b1 T^a1 ... R^bn with <v, g v> = 0, g v != +-v"""
    bs = list(range(1, order)) if order else [b for b in range(-bmax, bmax+1) if b]
    RP = {b: power(R, b) for b in bs}; as_ = [a for a in range(-amax, amax+1) if a]
    layer = [((('R', b),), app(RP[b], v)) for b in bs]
    for n in range(1, depth+1):
        for w, u in layer:
            if pair(v, u) == 0 and u not in (v, tuple(-c for c in v)): return w, n
        if n == depth: return None, sum(1 for _ in layer)
        new = []; seen = set()
        for w, u in layer:
            for a in as_:
                u1 = app(T(a), u)
                if u1 == u: continue
                for b in bs:
                    u2 = app(RP[b], u1); key = max(u2, tuple(-c for c in u2))
                    if key in seen: continue
                    seen.add(key); new.append(((('R', b), ('T', a)) + w, u2))
        layer = new

def word(w, R):
    M = I4
    for s, e in w: M = mul(M, power(R, e) if s == 'R' else T(e))
    return M
def show(w): return ' '.join(f'{s}^{e}' if e != 1 else s for s, e in w)
def reduce_word(w, order):                              # normal form in <T> * <R>, R of the given order modulo +-1
    out = []
    for s, e in w:
        if out and out[-1][0] == s: e += out.pop()[1]
        if s == 'R' and order: e %= order
        if e: out.append((s, e))
    return out

for ex, (d, k), name, arith in CASES:
    U = ((1, 1, 0, 0), (0, 1, 0, 0), (d, d, 1, 0), (0, -k, -1, 1)); R = mul(T(1), U)
    for M in (U, R, T(1)): assert mul(tr(M), mul(J, M)) == J
    n4 = sp.eye(4)*0 + sp.Matrix(U) - sp.eye(4); assert n4**4 == sp.zeros(4) and n4**3 != sp.zeros(4)
    assert all(app(T(1), u) == tuple(c + pair(u, v)*(-1)*z for c, z in zip(u, v)) or
               app(T(1), u) == tuple(c + pair(u, v)*z for c, z in zip(u, v)) for u in ((1, 2, 3, 5), (0, 1, 1, -1)))
    cp = sp.Matrix(R).charpoly(x).as_expr()
    want = sp.prod([x - sp.exp(2*sp.pi*sp.I*sp.Rational(a)) for a in ex.split()])
    assert all(abs(sp.N(cp.subs(x, t) - want.subs(x, t))) < 1e-9 for t in (2, 3, -5, 7, 11))
    order = next((j for j in range(1, 25) if power(R, j) in (I4, neg(I4))), None)
    if arith:
        g, n = search(R, order, 4, 6, 3); assert g, name
        G = word(g, R); u = app(G, v); C = mul(G, mul(T(1), inv(G)))
        assert pair(v, u) == 0 and mul(T(1), C) == mul(C, T(1)) and C != T(1)
        ginv = tuple((s, -e) for s, e in reversed(g))
        comm = (('T', 1),) + g + (('T', 1),) + ginv + (('T', -1),) + g + (('T', -1),) + ginv
        assert word(comm, R) == I4 and len(reduce_word(comm, order)) > 0
        print(f"{name:12s} alpha = {ex:22s} order of R mod +-1: {order}; g = {show(g)}, g v = {u}, [T, g T g^-1] = 1; reduced length {len(reduce_word(comm, order))}")
    else:
        g, cnt = search(R, order, 3, 6, 3); assert g is None, (name, g)
        print(f"{name:12s} alpha = {ex:22s} order of R mod +-1: {order}; thin, no mutually local pair among {cnt} longest words tested")

# ---- sextic: X_6 in P(1,1,1,1,2), graded pieces R_n (n < 6) of C[x1..x4, y]
X = sp.symbols('x1:5'); y = sp.symbols('y')
def basis(n): return [sp.Mul(*[X[i]**e[i] for i in range(4)])*y**j for j in range(n//2+1) for e in itertools.product(range(n-2*j+1), repeat=4) if sum(e) == n-2*j]
B1, B2, B3 = basis(1), basis(2), basis(3); assert (len(B1), len(B2), len(B3)) == (4, 11, 24)
i2 = {m: i for i, m in enumerate(B2)}; i3 = {m: i for i, m in enumerate(B3)}
d1 = sp.zeros(11, 16)
for i in range(4):
    for j in range(4): d1[i2[X[i]*X[j]], 4*i+j] = 1
d2 = sp.zeros(24, 44)
for i in range(4):
    for j, m in enumerate(B2): d2[i3[X[i]*m], 11*i+j] = 1
L2 = list(itertools.combinations(range(4), 2)); k2 = sp.zeros(44, 24)
for a, (i, j) in enumerate(L2):
    for l in range(4): k2[11*j+i2[X[i]*X[l]], 4*a+l] += 1; k2[11*i+i2[X[j]*X[l]], 4*a+l] -= 1
assert d2*k2 == sp.zeros(24, 24)
r1, r2, rk = d1.rank(), d2.rank(), k2.rank()
hA1 = {-1: 16-r1, 0: 11-r1}; assert hA1 == {-1: 6, 0: 1}           # H*(A_1(1)), A_1 = Phi(O)
kerd2 = 44 - r2; assert (r2, kerd2, rk) == (24, 20, 20)
hA2 = {-2: 24-rk, -1: 4 + kerd2 - rk, 0: 24-r2}                     # H*(A_2(1)) = Hom*(O, Phi^3 O)[2]
assert hA2 == {-2: 4, -1: 4, 0: 0}
print('sextic: dim Hom*(O, Phi^3 O) = 4 + 4 in neighbouring degrees, Euler number 0')
print('all checks passed')
