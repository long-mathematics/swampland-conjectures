"""Finite algebra checks for the integral-current hole comparison."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from sympy import Matrix, diff, simplify, symbols

def projections():
    rng=Random(860157)
    for d in (2,3):
        n=d+3
        for _ in range(4):
            frame=Matrix(n,d+6,[rng.randrange(-7,8) for _ in range(n*(d+6))])
            gram=(frame*frame.T).det()
            assert gram>0
            terms=[0]*(d+1)
            for subset in combinations(range(d+6),n):
                terms[sum(i<d for i in subset)]+=frame[:,list(subset)].det()**2
            assert sum(terms)==gram
            assert 0<=terms[d]+terms[d-1]<=gram
            # Restrict to a fixed internal four-plane and contract with
            # a unit (d-1)-covector in the external factor.
            c=Matrix([rng.randrange(-8,9) for _ in range(d)])
            val=0
            for internal in combinations(range(d,d+6),4):
                minors=Matrix([(-1)**i*frame[:,[j for j in range(d) if i!=j]+list(internal)].det()
                               for i in range(d)])
                val+=c.dot(minors)**2
            assert val<=terms[d-1]*c.dot(c)

def cost():
    for n in range(1,65):
        for j in range(1,n+1):
            x=F(j,n)
            w=1-x*x
            assert x*x+w*w<=1
            for v in (F(0),F(1,7),F(1),F(100)):
                assert (x+v*w)**2<=1+v*v
        # Integral lost to one well at distance zero on a half-interval.
        a=F(1,n)
        for u in (F(1),F(2),F(10)):
            assert a+a*a*(1/a-1/u)<=2*a
    R,m,t=symbols("R m t",positive=True)
    for d in range(2,8):
        f=d*m*R**(d-1)-t*R**d
        critical=(d-1)*m/t
        assert simplify(diff(f,R).subs(R,critical))==0
        assert simplify(f.subs(R,d*m/t))==0
        assert simplify(f.subs(R,critical)-(d-1)**(d-1)*m**d/t**(d-1))==0

if __name__=="__main__":
    projections()
    cost()
    print("Orthogonal slices, phase loss, and spatial and Euclidean barriers passed.")
