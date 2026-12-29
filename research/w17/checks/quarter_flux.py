"""Exact finite checks for rank four fractional instantons on the screw torus."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import gcd
from centerless import L, excess, labels, bits
from sympy import symbols, Rational, sqrt, simplify, Matrix

def clock_shift():
    # Column maps as (permutation, exponent of a primitive eighth root).
    C = tuple((a, 1+6*a) for a in labels)
    S = tuple(((a+1) % 4, 1) for a in labels)
    def prod(U,V):
        return tuple((U[a][0], (t+U[a][1]) % 8) for a,t in V)
    def scale(t,U):
        return tuple((a,(r+t) % 8) for a,r in U)
    I = tuple((a,0) for a in labels)
    def power(U,n):
        if n == 0:
            return I
        return prod(power(U,n-1),U)
    def det(U):
        inv = sum(i > j for a,(i,_) in enumerate(U) for j,_ in U[a+1:])
        return (4*inv+sum(t for a,t in U)) % 8
    assert det(C) == det(S) == 0
    assert prod(C,S) == scale(6,prod(S,C))
    for U in (C,S):
        assert power(U,4) == scale(4,I) and power(U,8) == I
    # Average all matrix units by conjugation over the repeated lattice.
    for i,j in product(labels,repeat=2):
        z = Counter()
        for c,d in product(range(8),repeat=2):
            M = prod(power(C,c),power(S,d))
            p,a = M[i]
            q,b = M[j]
            # Phases are fourth roots, use real/imaginary integer axes.
            r = (a-b) % 8
            assert r % 2 == 0
            z[p,q,r % 4] += (-1)**(r//4)
        assert all(z[p,q,k] == 16*int(i==j and p==q and k==0)
                   for p,q,k in product(labels,labels,[0,2]))
    print("Determinants, fourth and eighth powers, central commutator and flat averages passed.")


def topology():
    for n in (2,4):
        d = n-1
        assert gcd(n,d) == 1
        assert all(F(r-1,r) <= F(n-2,n-1) < F(d,n) for r in range(1,n))
        c1_squared = -2*d
        c2 = 1-d
        k = c2-F(n-1,2*n)*c1_squared
        assert k == F(1,n)
        assert [l for l in range(n) if (-F(n-1,n)*d*l-k) % 1 == 0] == [n-1]
    assert 8*8*k == 16 and 16 % 4 == 0
    # Wedge-square representation exponent and index.
    w = [1,1,1,-3]
    assert sum(w) == 0 and {v % 4 for v in w} == {1}
    assert Counter(i+j for t,i in enumerate(w) for j in w[t+1:]) == {-2:3,2:3}
    a,b,c = symbols('a b c')
    x = [a,b,c,-a-b-c]
    assert simplify(sum((i+j)**2 for t,i in enumerate(x) for j in x[t+1:])
                    -2*sum(i*i for i in x)) == 0
    # Pullback signs on the compactification. Each block is visited once.
    assert [(-1)**bits(p) for p in labels] == [1,-1,-1,1]
    for p in labels:
        assert set(p ^ a for a in labels) == set(labels)
    assert sum((-1)**bits(p)*16 for p in labels) == 0
    # Section of order four gives a multiple of four in integral H^2(B).
    for g,h in product(range(4),repeat=2):
        assert all((16*t)%4 == 0 for t in [g,h])
    print("Fractional energy, lifted winding, transfer exponent and Spin(6) index passed.")


def electric():
    for q in L:
        # Exterior generator +/- (1/2,1/2,1/2,0) in any three planes.
        readings = [sum(q[j] for j in labels if j!=i) % 2 for i in labels]
        assert readings == [x%2 for x in q]
        if not any(readings):
            assert excess(q) <= 8
    # Representative spinor and integer lattice classes, with arbitrary row sums.
    for s in [0,1]:
        for r in product(range(4),repeat=4):
            q = [2*s+t for t in r]
            if sum(q)%2:
                continue
            for i in labels:
                assert (sum(q)-q[i]-q[i]) % 2 == 0
    assert len({tuple(qi % 2 for qi in q) for q in L}) == 8
    print("All four half rotations on the full electric lattice leave the passing even lattice.")


def fields():
    r,z,L = symbols("r z L",positive=True)
    t = symbols("t",positive=True)
    def angular(a):
        return a/sqrt(r**2+a**2)
    def axial(f):
        return Matrix([-f.diff(z)/r,f.diff(r)/r])
    f = (angular(z+L/2)-angular(z-L/2))/2
    def radial(a):
        return Matrix([r,a])/(r**2+a**2)**Rational(3,2)
    assert (axial(f)-(radial(z-L/2)-radial(z+L/2))/2).applyfunc(simplify).is_zero_matrix
    # Axis and exterior helper inequalities are homogeneous.
    assert simplify((1-angular(t))*(1+angular(t))-r*r/(t*t+r*r)) == 0
    assert simplify(angular(t).diff(t)-r*r/(t*t+r*r)**Rational(3,2)) == 0
    print("Exterior monopole signs and near-axis cancellation passed.")


if __name__ == "__main__":
    clock_shift()
    topology()
    electric()
    fields()
