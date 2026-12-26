"""Exact untwisted and fixed-curve tests for the linear G21 examples.

Run with Python >= 3.10 and SymPy 1.14. No database or project dependencies.
Every nonidentity group element is tested, with all component labels before
division by centralizer orbits. Points do not contribute to h^(2,1).
"""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod

from sympy import Matrix, Rational, ZZ, diag, eye, zeros
from sympy.matrices.normalforms import hermite_normal_form as hnf
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

if not __debug__:
    raise RuntimeError("Run without -O. This test uses assertions.")

# Ambient coordinates are the three coefficients of 1 followed by three
# coefficients of w, with w^2 + d*w + 1 = 0 (d=1 Eisenstein, d=0 Gaussian).
I, E = eye(3), eye(6)
u = Matrix([1, 1, 1])
b = I[:, :2]
b[2, 0] = b[2, 1] = -1
P = I[:, [1, 2, 0]]
S = I[:, [1, 0, 2]]
R = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])


def root(d):
    return Matrix.vstack(Matrix.hstack(zeros(3), -I),
                         Matrix.hstack(I, -d*I))


def cmul(a, b, d):
    x, y = a
    z, t = b
    return x*z - y*t, x*t + y*z - d*y*t


def cdet(M, d):
    a = b = 0
    for p in permutations(range(3)):
        sign = 1 if p in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
        v = (sign, 0)
        for j, i in enumerate(p):
            v = cmul(v, (M[i, j], M[i+3, j]), d)
        a += v[0]
        b += v[1]
    return a, b


def closure(generators, size):
    group = {tuple(E): E}
    stack = [E]
    while stack:
        t = stack.pop()
        for m in generators:
            h = m*t
            if tuple(h) not in group:
                group[tuple(h)] = h
                stack.append(h)
                assert len(group) <= size
    assert len(group) == size
    return list(group.values())


def smith(m):
    domain = DomainMatrix.from_Matrix(m).convert_to(ZZ)
    D, U, V = (n.to_Matrix() for n in smith_normal_decomp(domain))
    assert U*m*V == D and abs(U.det()) == abs(V.det()) == 1
    assert D.is_diagonal()
    return D, U, V


def component_test(g, group):
    # For a linear torus automorphism, pi_0(Fix g) = tors coker(1-g).
    # If U(1-g)V=D, label coordinates transform by U. The last columns
    # of V span the tangent space over the rationals.
    D, U, V = smith(E-g)
    rank = sum(x != 0 for x in D.diagonal())
    assert rank in (4, 6)
    if rank == 6:
        return None
    moduli = [abs(int(D[j, j])) for j in range(rank)]
    assert all(moduli)
    centralizer = [m for m in group if m*g == g*m]
    useful = [U*m*U.inv() for m in centralizer if m*V[:, rank:] != V[:, rank:]]
    for x in product(*(range(k) for k in moduli)):
        label = Matrix(list(x)+[0, 0])
        # On this elliptic component some centralizer element must
        # stabilize the label and have nonidentity tangent action.
        for n in useful:
            delta = (n-E)*label
            assert delta[4] == delta[5] == 0
            if all(delta[j] % k == 0 for j, k in enumerate(moduli)):
                break
        else:
            raise AssertionError(("surviving curve", g, label))
    return prod(moduli)


def run(name, d, L, generators, size, expected_period_index, expected_cup):
    w = root(d)
    group = closure(generators, size)
    action = []
    x = y = 0
    Linv = L.inv()
    for m in group:
        assert m*w == w*m and cdet(m[:, :3], d) == (1, 0)
        n = Linv*m*L
        assert all(t.is_Integer for t in n) and n.det() == 1
        action.append(n)
        tr = m[:3, :3].trace(), m[3:, :3].trace()
        a, b0 = cmul(tr, tr, d)
        x += a
        y += b0
    # det V=1 gives H^(2,1) = V tensor V. Average the squared character.
    assert (x, y) == (0, 0)
    counts = Counter(component_test(g, action) for g in action if g != E)
    points = counts.pop(None, 0)

    # Compute all 20 periods by determinants and obtain a basis A for their
    # integer span in (1,w). The two coefficient forms in this basis span
    # the saturated extreme plane, since their columns generate Z^2.
    triples = list(combinations(range(6), 3))
    periods = Matrix([cdet(L[:, list(t)], d) for t in triples]).T
    A = hnf(periods)
    assert abs(A.det()) == expected_period_index
    coeff = A.inv()*periods
    assert all(t.is_Integer for t in coeff)
    assert hnf(Matrix(coeff.tolist())) == eye(2)
    cup = 0
    for j, t in enumerate(triples):
        k = triples.index(tuple(i for i in range(6) if i not in t))
        cup += (-1)**(sum(t)-3)*coeff[0, j]*coeff[1, k]
    assert abs(cup) == expected_cup and size % cup == 0
    print(f"{name}: |G|={size}, untwisted=0, surviving curves=0, "
          f"point elements={points}, curve elements by #labels={dict(sorted(counts.items()))}, "
          f"torus period basis={A.tolist()}, cup={abs(cup)}, index={size//abs(cup)}")


def real_cycle(d, L, W, g, order, expected):
    # W gives the primitive ambient real three-lattice. Solve L x = W y
    # in integers. The kernel columns give a basis of the intersection.
    D, _, V = smith(Matrix.hstack(L, -W))
    assert all(D[i, i] for i in range(6))
    C = L*V[:6, 6:]
    assert C == W*V[6:, 6:]
    assert g**order == E and all(g**k != E for k in range(1, order))
    a = (C.T*C).inv()*C.T*g*C
    assert C*a == g*C and all(t.is_Integer for t in a) and a.det() == 1
    value = cdet(C, d)
    assert value in [tuple(s*order*x for x in expected) for s in (-1, 1)]
    print(f"  invariant real torus: period {value} before dividing by {order}")


z = root(1)
p = diag(P, P)
M = Matrix.hstack(b, 2*I[:, 2])
L2 = diag(M, M)  # sum zero modulo 2
rotation = diag(R, R)
edge = diag(-S, -S)
run("S4 x mu3", 1, L2, [p, rotation, edge, z], 72, 4, 3)
real_cycle(1, L2, E[:, :3], p, 3, (Rational(2, 3), 0))
# The quarter-turn fixes the third axis here. Test both real tori with
# unscaled coordinate periods, before the paper's normalization by 1/2.
real_cycle(1, L2, E[:, :3], rotation, 4, (Rational(1, 2), 0))
real_cycle(1, L2, E[:, [0, 1, 5]], rotation, 4, (0, 1))
run("D8 x mu3", 1, L2, [rotation, edge, z], 24, 4, 3)
run("permutation x mu3", 1, E, [p, z], 9, 1, 3)
real_cycle(1, E, E[:, :3], p, 3, (Rational(1, 3), 0))
run("scalar mu3", 1, E, [z], 3, 1, 3)

i = root(0)
first = diag(1, -1, 0)
second = diag(0, 1, -1)
h = i*diag(first, first)+diag(0, 0, 1, 0, 0, 1)
k = i*diag(second, second)+diag(1, 0, 0, 1, 0, 0)
L = hnf(Matrix.hstack(E[:, :3]*u, (i-E)*diag(b, b), 2*E))
assert abs(L.det()) == 8
run("Gaussian product", 0, E, [h, k], 16, 1, 4)
run("Gaussian glued", 0, L, [h, k], 16, 4, 8)
W = Matrix.hstack(E[:, 0]+E[:, 1], E[:, 3]-E[:, 4], E[:, 2])
real_cycle(0, L, W, h, 4, (0, 1))
