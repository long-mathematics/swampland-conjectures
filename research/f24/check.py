"""Exact checks for the invariant Dwork lattice and shifted shell tests.

Run with standard Python 3. All matrices have order at most six.
"""

from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, prod


def transpose(A):
    return [list(r) for r in zip(*A)]


def times(A, B):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*B)] for r in A]


def scale(k, A):
    return [[k*x for x in r] for r in A]


def minor(A, I, J):
    return [[A[i][j] for j in J] for i in I]


def det(A):
    if not A:
        return 1
    return sum((-1)**i*x*det([r[:i] + r[i+1:] for r in A[1:]])
               for i, x in enumerate(A[0]) if x)


def inverse(A):
    d = det(A)
    I = list(range(len(A)))
    return [[Fr((-1)**(i+j)*det(minor(A, I[:j]+I[j+1:], I[:i]+I[i+1:])), d)
             for j in I] for i in I]


def smith(A):
    assert all(int(x) == x for r in A for x in r)
    ds = [1]
    for k in range(1, len(A)+1):
        ids = list(combinations(range(len(A)), k))
        ds.append(gcd(*(abs(int(det(minor(A, I, J)))) for I in ids for J in ids)))
    assert all(b and b % a == 0 for a, b in zip(ds, ds[1:]))
    return tuple(b//a for a, b in zip(ds, ds[1:]))


def dot(A, x, y):
    return sum(x[i]*A[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))


def pham():
    # Work directly in the full diagonal group, reducing by scalars
    # with the last coordinate. Then sum over the product-one cosets.
    poly = Counter()
    for bits in product(range(2), repeat=6):
        g = tuple((i-bits[5]) % 6 for i in bits[:5])
        poly[g] += (-1)**sum(bits)
    coeff = [0]*6
    sizes = [0]*6
    for g in product(range(6), repeat=5):
        coeff[sum(g) % 6] += poly[g]
        sizes[sum(g) % 6] += 1
    assert sizes == [1296]*6
    assert coeff == [2, -6, 15, -20, 15, -6]
    full = [[coeff[(i-j) % 6] for j in range(6)] for i in range(6)]
    assert all(sum(row) == 0 for row in full)
    C = [row[:5] for row in full[:5]]
    assert det(C) == 6**5
    B = scale(1296, inverse(C))
    assert scale(2, B) == [
        [795,1248,891,-96,-453], [1248,2496,2592,1248,-96],
        [891,2592,3483,2592,891], [-96,1248,2592,2496,1248],
        [-453,-96,891,1248,795]]
    for q in product(range(2), repeat=5):
        assert dot(B, q, q) % 1 == Fr((q[0]+q[2]+q[4]) % 2, 2)
    E = [[int(i == j) for j in range(5)] for i in range(5)]
    E[0] = [2,0,-1,0,-1]
    X = times(B, E)
    assert X == [
        [795,624,48,-48,-624], [1248,1248,672,624,-672],
        [891,1296,1296,1296,0], [-96,624,1344,1248,672], [-453,-48,672,624,624]]
    M = times(transpose(E), X)
    gl, am = smith(X), smith(M)
    assert gl == (3,144,1296,1296,1296)
    assert am == (6,144,1296,1296,1296)
    assert det(M) == prod(am) == 4*6**15
    assert 6*prod(gl)**2 == det(M)*6**16
    assert all(t.denominator == 1 for r in scale(1296, inverse(X)) for t in r)
    a = [1,-1,1,-1,1]
    F = times(B, [[v] for v in a])
    assert scale(2, F) == [[81],[0],[81],[0],[81]]
    assert dot(B, a, a) == Fr(243, 2)
    assert Fr(243, 4*81**2) == Fr(1, 108)
    assert gcd(*(int(x) for r in M for x in r)) == 6
    print("Smith factors of glue and invariant Gram matrix:", gl, am)


def pairing(a, b):
    m = sum(x == y for x, y in zip(a, b))
    return (1-(-5)**m)//6


even = list(product((0,2,4), repeat=3))


def F_pair(a):
    return sum(pairing(a, b) for b in even) - Fr(9, 2)


def diff_pair(D, Dp):
    a, b = D
    c, d = Dp
    return pairing(a, c)-pairing(a, d)-pairing(b, c)+pairing(b, d)


def F_diff(D):
    return F_pair(D[0])-F_pair(D[1])


def gram(ds):
    return [[diff_pair(d, e) for e in ds] for d in ds]


def planes():
    for a in product(range(6), repeat=3):
        assert F_pair(a) == (-1)**sum(a)*Fr(9, 2)
    assert sum(F_pair(a) for a in even) == Fr(243, 2)
    base = (0,0,0)
    ds = [(base, x) for x in ((1,0,0), (0,1,0), (0,0,1))]
    ps = [((2*j,)*3, (2*j+1,)*3) for j in range(3)]
    assert gram(ds) == [[50,30,30],[30,50,30],[30,30,50]]
    assert gram(ps) == [[42,0,0],[0,42,0],[0,0,42]]
    assert gcd(det(gram(ds)), det(gram(ps))) == 8
    z, y = (base, (2,0,0)), ds[1]
    assert gram([z, y]) == [[50,30],[30,50]]
    assert F_diff(z) == 0 and F_diff(y) == 9
    # Lift in the y direction in each parity of the normalized charge.
    for k in range(1, 12):
        m = 2**k
        for b in range(2):
            vals = {(25*b*b+(9+30*b)*t+25*t*t) % m for t in range(0, m, 2)}
            assert vals == set(range(b, m, 2))
    print("216 plane pairings, odd-prime determinants and dyadic lifts through 2^11 verified")


def grades():
    for weights, expected in [((-2,-1,0,1,2), [-3,-2,-1,-1]), ((-2,-1,1,2), [-3,-1])]:
        assert sorted(x+y for x,y in combinations(weights, 2) if x+y < 0) == expected
    h = Counter(sum(z)//6 for z in product(range(5), repeat=6) if sum(z) % 6 == 0)
    assert [h[k] for k in range(5)] == [1,426,1751,426,1]
    print("Flag dimensions 4 and 2, primitive Hodge dimensions", dict(sorted(h.items())))


if __name__ == "__main__":
    pham()
    planes()
    grades()
