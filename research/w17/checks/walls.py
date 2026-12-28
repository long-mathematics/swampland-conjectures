"""Exact tests of the projective cone branes and of the quadratic RR model."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from sympy import Matrix, eye, zeros, sqrt, simplify, ZZ
from sympy.matrices.normalforms import smith_normal_form
from frame import (K, A, Sp, H, Z, even, cw, k, d, cliff, integral)


I = eye(8)
S = Sp
H0 = H.extract(even, even)
P = -H0*(I + 2*S + 2*S**4)
assert P.is_positive_definite and P.det() == 625
assert S.T*P*S == P and S.T*H0*S == H0
assert H0*H0 == I and (H0*P)**2 == 5*I
assert all(P.inv()[i, i]*5 == 4 for i in range(8))

# Compare the positive form to the volume of the positive four-plane in
# the Clifford realization. 'volume' is sqrt(5) times the unit operator.
volume = zeros(16)
for pi in permutations(range(4)):
    n = sum(pi[i] > pi[j] for i, j in combinations(range(4), 2))
    a = eye(16)
    for j in pi:
        a *= cliff(K[:, j])
    volume += (-1)**n * a / 6
assert volume**2 == 5*eye(16)
assert (H*volume).extract(even, even) == P


def smith(M):
    return sorted(abs(n) for n in smith_normal_form(M, domain=ZZ).diagonal())


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def functional(v, matrix):
    """The row giving the coefficient of v mod 5."""
    i = next(i for i, x in enumerate(v) if x % 5 != 0)
    a = matrix[i, :] * pow(int(v[i]), -1, 5) % 5
    assert (v*a-matrix) % 5 == zeros(*matrix.shape)
    return a


def residue(v, row):
    return int(row.dot(v) % 5)


vac = functional(5*Z*k, 5*Z*cw[:, even])
independent = (5*(I-S).inv())[0, :]
assert integral(independent)
labels = vac.col_join(independent)
assert smith(I-S) == [1]*6 + [5, 5]
assert labels*(I-S) % 5 == zeros(2, 8)
assert any(x % 5 for x in [labels[:, [i, j]].det() for i, j in combinations(range(8), 2)])


def label(v):
    return residue(v, vac), residue(v, independent)


# P-inverse has diagonal 4/5. A P norm <= 4 requires entries in {-1,0,1}.
rows = [[int(z) for z in r] for r in P.tolist()]
short = defaultdict(list)
for v in product((-1, 0, 1), repeat=8):
    norm = dot(v, [dot(x, v) for x in rows])
    if not norm or norm > 4:
        continue
    x = Matrix(v)
    assert norm == 4 and x.dot(H0*x) == 0
    assert [x.dot(H0*S**j*x) for j in range(5)] == [0, -1, 1, 1, -1]
    short[label(x)].append(x)
assert set(short) == set(product(range(5), repeat=2)) - {(0, 0)}
for vs in short.values():
    assert len(vs) == 5
    assert {tuple(v) for v in vs} == {tuple(S**j*vs[0]) for j in range(5)}
print("120 primitive null minima, one orbit in each of 24 nonzero residues")

# Elementary tachyon check. Common twist magnitudes 1/5 and 2/5.
# Times ten, the negative NS energy is -2. The cheapest nonzero normal
# spin requires an NS fermion costing 5. Internal modes cost 1 or more.
for a in range(1, 5):
    for j in range(1, 5):
        assert (a*j) % 5 != 0
        for J2 in range(-4, 5, 2):
            if (3*J2-a*j) % 5 == 0:
                assert -2 + 5*abs(J2)//2 > 0
    r = pow(a, -1, 5)
    R = S**r
    delta = I-R
    D = 2*I-R-R**4
    assert delta.T*P*delta == P*D
    # Fourier components of the two normal zero-mode spin weights.
    U = zeros(8)
    for j in range(5):
        sign = int((a*j-3) % 5 == 0) - int((a*j+3) % 5 == 0)
        U += sign*S**j
    assert U == R**3 - R**2 and -U*U == D
    omega = H0*U
    assert omega.T == -omega and smith(omega) == [1]*6+[5, 5]
    assert integral(delta*omega.inv())
    # The six unimodular extensions are the inverse images of lines.
    disc = (5*omega.inv()) % 5
    i, j = next((i, j) for i, j in combinations(range(8), 2) if disc[i, j])
    lifts = [disc[:, i] + t*disc[:, j] for t in range(5)] + [disc[:, j]]
    assert len({tuple((m*q) % 5) for q in lifts for m in range(5)}) == 25
    for q in lifts:
        assert integral(omega*q/5) and integral(delta*q/5)

    # Prove the inverse-square-root formula by squaring up to scale.
    sign = 1 if r in (1, 4) else -1
    B = I-sign*(5-2*sqrt(5))*P.inv()*H0
    test = (B**2*D).applyfunc(simplify)
    assert test == I*test[0, 0] and test[0, 0].is_positive
    # The wall jumps between all ten pairs of lifts in each residue.
    count = Counter()
    inverse = delta.inv()
    for vs in short.values():
        for x, z in combinations(vs, 2):
            b = inverse*(z-x)
            assert integral(b)
            count[b.dot(P*b), b.dot(H0*b)] += 1
    assert count == {(4, 0): 120, (6, -2*sign): 120}
print("All four powers: alternating pairing of determinant 25, six invariant extensions")
print("In each pentagon the five neighboring jumps are elementary wall charges")

# Conditional winding coordinate under induction of the swept seed.
for y in (Matrix([1, 0, 0, 0]), Matrix([1, 1, 0, 0])):
    loop = cliff(A*y)
    lon = functional(5*Z*d, 5*Z*cw*loop[:, even])
    assert (lon*(I-S)) % 5 == zeros(1, 8)
    bases = [vs[0] for key, vs in short.items() if key[0] == 1]
    assert {residue(x, lon) for x in bases} == set(range(5))
    example, = [x for x in bases if not residue(x, lon)]
    print("y", list(y), "vacuum 1 longitude 0", list(example))
