"""Chiral cycle lattice, gluing and magnetic orbits of the order-five island."""
from collections import Counter
from itertools import combinations, permutations, product
from sympy import Matrix, zeros, Rational as F
from sympy.matrices.normalforms import smith_normal_form

vertices = range(5)
edges = list(combinations(vertices, 2))
triangles = list(combinations(vertices, 3))
rho = Matrix([[2, -2, 0, 4, -4]])
W = Matrix([[2, 1, 0, -1, -2, 2, 4]])


def step(i, j):
    return [int(i == k)-int(j == k) for k in vertices]


def pair(i, j):
    fermion = {1: [0, 1], 2: [-1, 0], 3: [1, 0], 4: [0, -1]}
    return step(i, j) + fermion[(j-i) % 5]


def edge(i, j):
    return [int(e == (i, j))-int(e == (j, i)) for e in edges]


def triangle(i, j, k):
    return list(map(sum, zip(edge(i, j), edge(j, k), edge(k, i))))


def integral(b):
    return all(x.is_integer for x in b)


# Cycle basis at vertex 0. Rows in the original seven coordinates.
labels = [(0, 1), (0, 2), (4, 1), (1, 3), (4, 3), (2, 1),
          (2, 3), (0, 3), (0, 4), (2, 4)]
all_b = Matrix([triangle(*t) for t in triangles])
all_u = Matrix([pair(*p) for p in labels])
B, U = all_b[:6, :], all_u[:6, :]
G = U*U.T
assert all_b*all_b.T == all_u*all_u.T
assert integral(all_u*W.T/5)
assert G.det() == 125 and (W.dot(W)-rho.dot(rho))/50 == -F(1, 5)
assert sorted(abs(n) for n in smith_normal_form(G).diagonal()) == [1, 1, 1, 5, 5, 5]
assert all_b*Matrix([step(i, j) for i, j in edges]) == zeros(10, 5)
assert set(labels + [(j, i) for i, j in labels]) == set(permutations(vertices, 2))
# Exhaust short vectors independently. In the internal rank six, squared length
# less than four bounds each of the seven ambient entries by one.
short = set()
for v in product((-1, 0, 1), repeat=7):
    if not sum(v[:5]) and not W.dot(Matrix(v)) % 5 and 0 < sum(x*x for x in v) < 4:
        short.add(v)
assert short == {tuple(pair(i, j)) for i, j in permutations(vertices, 2)}

# Right charge basis b_i, images of e_i-e_(i+1).
b = Matrix([[1, -2, 2, 0, -1], [-2, 2, 0, 1, -1],
            [2, -1, -2, 1, 0], [-2, -1, 1, 0, 2]]) / 5
J = Matrix([step(i, i+1) for i in range(4)])
assert 5*b*b.T == J*J.T and (b*b.T).det() == F(1, 125)


def glue(q):
    # p = original right label. Use the same left label then solve the
    # shifted projection with one integral fermion charge.
    k, = [j for j in vertices if len({v % 5 for v in 5*q-j*rho}) == 1]
    p = q-k*rho/5
    a = (p*(W[:, :5]-rho).T)[0]-k
    assert a.is_integer
    z = p.row_join(Matrix([[0, a % 5]]))
    assert (z.dot(W)-p.dot(rho)-k) % 5 == 0
    return (z+k*W/5)*U.T*G.inv()


X = Matrix.vstack(*(glue(b[i, :]) for i in range(4)))
assert integral(X*G) and integral(X*G*X.T-b*b.T)
assert integral(5*X) and integral(5*G.inv())
assert len({tuple((Matrix([c])*X*5).applyfunc(lambda z: z % 5))
            for c in product(vertices, repeat=4)}) == 125

# The characteristic vector is a signed Eulerian orientation of K_5.
gamma = Matrix([[0]*5+[1, -3]])
gc = gamma*U.T*G.inv()
assert gc*U == gamma and gamma.dot(W) == -10
assert all(abs(x) == 1 for x in gc*B)


def odd(o):
    return sum(o[i] > o[j] for i, j in edges) % 2


def left(o):
    return Matrix([triangle(o[i], o[j], o[k]) for i, j, k in triangles[:6]])*B.T*G.inv()


def right(o):
    return Matrix([step(o[i], o[i+1]) for i in range(4)])*J.T*(J*J.T).inv()


def conjugate(o):
    r = (1, 0, 2, 4, 3)
    return tuple(r[o[r[i]]] for i in vertices)


def permute(x, o):
    return tuple(x[o.index(i)] for i in vertices)


for i in range(6):
    assert (G[i, i]-U[i, :].dot(gamma)) % 2 == 0
for i in range(4):
    n = (X[i, :]*G*X[i, :].T)[0]-b[i, :].dot(b[i, :])
    assert (n-(X[i, :]*G*gc.T)[0]) % 2 == 0
A5 = []
for o in permutations(vertices):
    V = left(o)
    R = right(conjugate(o))
    assert integral(V) and integral(R) and V*G*V.T == G
    assert integral(X*V-R*X)
    assert V.det() == R.det() == (-1)**odd(o)
    delta = (gc*V-gc)/2
    assert integral(delta) and (delta*G*delta.T)[0] % 2 == odd(o)
    if not odd(o):
        A5.append(o)
assert len(A5) == 60
print("All 120 gluing actions matched. Both chiralities preserved on A5.")


def coords(v):
    z = Matrix([v])*b.T*(b*b.T).inv()*J
    assert integral(z)
    return tuple(int(a % 5) for a in z)


def orbit(v):
    return {permute(v, o) for o in A5}


def linear_span(vectors):
    span = {(0,)*5}
    for v in vectors:
        if v not in span:
            span = {tuple((x+k*y) % 5 for x, y in zip(a, v)) for a in span for k in vertices}
    return span


u = coords((1, 0, -1, 0, 0))
v = coords((1, -1, 0, 0, 0))
c = coords(tuple(F(i, 5) for i in (-3, 3, 0, 4, -4)))
assert permute(u, (3, 4, 1, 2, 0)) == c and (3, 4, 1, 2, 0) in A5
assert coords((1, 1, 0, -1, -1)) == (4,)*5
distinct = set(permutations(vertices))
assert len(orbit(u)) == len(orbit(v)) == 60
assert orbit(u) | orbit(v) == distinct
remaining = {(*z, -sum(z) % 5) for z in product(vertices, repeat=4)}
counts = Counter()
while remaining:
    a = min(remaining)
    group = orbit(a)
    assert group <= remaining
    remaining -= group
    n = sum(x*x for x in a) % 5
    assert (not n) == (len(set(a)) in (1, 5))
    assert len(linear_span(group)) == (625 if len(set(a)) > 1 else 5 if any(a) else 1)
    counts[len(group)] += 1
print("A5 orbits by size", sorted(counts.items()))
print("Quantum representatives", u, v, "and cone", c)
