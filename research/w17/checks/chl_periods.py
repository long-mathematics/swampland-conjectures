"""Integral K3 mapping torus, relative Page signs and finite CHL characters."""
from itertools import product
import sympy as sp


def sign(a, b):
    assert not set(a) & set(b)
    return (-1)**sum(i > j for i in a for j in b)


# (theta,phi,y,X) is positive. On the southern disk the boundary is -phi.
e, t, da = (2,), (1,), (0,)
x1, x2 = (3, 4), (5, 6)
f4 = da+t+x2
assert -sign(e+x1, f4) == -1  # (-e b) dA t b' has coefficient -A'
assert sign(t+e+x1, x2) == 1
assert sign(da, t+e+x1+x2) == 1
A_north, A_south = 1, 0
assert -sign(e+x1, f4)*(A_south-A_north) == sign(t+e+x1, x2)*A_north

U = sp.Matrix([[0, 1], [1, 0]])
for p in (5, 7):
    I = -sp.diag(U, 5*U, 5*U) if p == 5 else -sp.diag(7*U, sp.Matrix([[4, 1], [1, 2]]))
    dim = 24 // (p+1)
    assert 22-I.rows == dim*(p-1)
    assert abs(I.det()) == p**dim
    assert sp.cyclotomic_poly(p, sp.Symbol("t")).subs(sp.Symbol("t"), 1)**dim == abs(I.det())
    dual = I.inv()
    assert all(v.is_Integer for v in p*dual)
    assert all(v % 2 == 0 for v in (p*dual).diagonal())
    # Use a dual generating set whose pairing modulo p is nonsingular.
    indices = (2, 3, 4, 5) if p == 5 else (0, 1, 2)
    lifts = dual[:, list(indices)]
    pairing = p*lifts.T*I*lifts
    assert pairing.det() % p and pairing[0, 1] == -1
    reps = [sp.zeros(dim, 1), *sp.eye(dim).columnspace()]
    reps.append(reps[1]+reps[2])
    # p chi = n - X^T pairing b - k b^T pairing b/2
    rows = []
    for rep in reps:
        xpart = -rep.T*pairing
        kpart = (xpart*rep)[0]/2
        assert kpart.is_Integer
        rows.append([*map(int, xpart), 1, int(kpart)])
    M = sp.Matrix(rows)
    assert M.det() % p
    mixed = M[-1, :]-M[1, :]-M[2, :]+M[0, :]
    assert list(mixed) == [0]*(dim+1)+[1]
    # Check every residue, both with no offset and with delta = -2/p.
    survivors = [[], []]
    bad_count = 0
    gram = pairing.tolist()
    for charge in product(range(p), repeat=dim+2):
        X, n, k = charge[:-2], charge[-2], charge[-1]
        q = sum(int(gram[i][j])*X[i]*X[j] for i in range(dim) for j in range(dim))
        assert q % 2 == 0
        bad_count += (q//2+n*k) % p not in (0, 1)
        for index, offset in enumerate((0, -2)):
            if all((sum(a*b for a, b in zip(row, charge))+offset*k) % p == 0 for row in rows):
                survivors[index].append(charge)
    assert survivors == [[(0,)*(dim+2)]]*2
    # Spectral flow of the complete integral lattice, using dual coordinates for x.
    gram_full = sp.diag(dual, U/p)
    def flow(b):
        mat = sp.eye(I.rows+2)
        mat[:-2, -1] = I*b
        mat[-2, :-2] = -p*b.T
        mat[-2, -1] = -p*(b.T*I*b)[0]/2
        assert all(a.is_Integer for a in mat)
        assert mat.T*gram_full*mat == gram_full
        return mat
    for v, w in product(reps, repeat=2):
        assert flow(lifts*v)*flow(lifts*w) == flow(lifts*(v+w))
    # An order-p^2 correction can hide x with p d = 2. Its order is exact.
    x = lifts[:, 0]-2*lifts[:, 1]
    assert (x.T*I*x)[0]/2 == sp.Rational(2, p)
    assert abs((x.T*I*lifts[:, 1])[0]/p) == sp.Rational(1, p*p)
    for v in reps:
        b = lifts*v
        xb = (x.T*I*b)[0]
        corr = xb/p
        assert (-xb-p*(b.T*I*b)[0]/2+p*corr).is_Integer
    print("order", p, "tested", p**(dim+2), "classes,", bad_count,
          "residues outside {0,1},", len(rows), "readings suffice")
print("relative signs, integral lattice, spectral flow, finite kernels and correction test passed")
