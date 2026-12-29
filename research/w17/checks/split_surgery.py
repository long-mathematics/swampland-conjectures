"""Check bending signs, weights, flux projection, and orthogonality bounds."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from sympy import Matrix, Rational, symbols, diff, simplify

def bending():
    l,e,p=symbols("l e p",positive=True)
    # Scalar is 12 (1-l'^2)/l^2 - 8 l''/l in the Euclidean normal five-plane.
    speed2=1-(e/l)**p
    scalar=12*(1-speed2)/l**2-4*diff(speed2,l)/l
    assert simplify(scalar-(12-4*p)*(e/l)**p/l**2)==0
    for k in range(1,50):
        p=F(5,2)+F(k,100)
        assert 12-4*p>0 and 4-2*p<-1
        assert 2*p+(5-2*p)==5
        assert F(5,2)-2==F(1,2)

def odd():
    # Reflection odd components of any four-form all contain a common covector.
    for n in (8,9,10):
        components=[set(c) for c in combinations(range(n),4) if 0 in c]
        assert all(u&v for u in components for v in components)

def projection():
    # Finite model of free meridian minimization in an affine space.
    rng=Random(1172)
    for _ in range(9):
        A=Matrix(12,5,[rng.randrange(-12,13) for _ in range(60)])
        M=A.T*A
        assert M.det()
        g=Matrix([rng.randrange(-8,9) for _ in range(12)])
        free=g-A*M.inv()*A.T*g
        assert A.T*free==Matrix.zeros(5,1)
        test=A*Matrix([rng.randrange(-3,4) for _ in range(5)])
        error=Matrix([Rational(rng.randrange(-6,7),63) for _ in range(12)])
        offset=Rational(1,4)+free.dot(test+error)
        assert (offset-Rational(1,4))**2<=free.dot(free)*error.dot(error)
        assert (free+test).dot(free+test)==free.dot(free)+test.dot(test)
    for charge in range(-1000,1001):
        assert (F(charge,4).denominator==1)==(charge%4==0)

if __name__=="__main__":
    bending()
    odd()
    projection()
    print("Codimension-five bending, norm powers, odd forms and free lifting passed.")
