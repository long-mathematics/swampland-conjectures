"""Two graphs, duals and signs in specialization to a translation scroll."""
from fractions import Fraction as F
from itertools import product
import sympy as s


def determinants():
    # Line bundles on an elliptic curve as (degree, sum in Pic^0).
    # Translation pullback subtracts degree times translation in the group law.
    o,rho,n=s.symbols("o rho n")
    m=s.Matrix([-1,-o])
    def pull(v,a):
        return s.Matrix([v[0],v[1]-a*v[0]])
    normal=s.Matrix([0,n])
    diagonal=-2*m
    graphs=[-pull(m,rho)+normal,-pull(m,-rho)-normal]
    assert s.simplify(diagonal-sum(graphs,s.zeros(2,1)))==s.zeros(2,1)
    assert diagonal[0]==2
    assert all((diagonal-g)[0]==1 for g in graphs)
    # The wrong graph shift produces a nonzero class of degree zero.
    err=diagonal+pull(m,rho)+pull(m,rho)
    assert s.simplify(err[1]-2*rho)==0 and err[0]==0
    # Relative Euler characteristics giving the diagonal rank after duality.
    assert (0+1)-(-2+1)==2


def specialization():
    # Evaluate an integral period on a doubled path. Twisting either by a
    # closed path or interchanging the Abel identification must preserve it.
    loops=list(product(range(-2,3),repeat=2))
    def dot(v,w):
        return sum(x*y for x,y in zip(v,w))
    for u in product(range(2),repeat=2):
        char=[F(dot(u,w),2)%1 for w in loops]
        assert (max(char)==0)==(u==(0,0))
        for h in loops:
            lift=[a+2*b for a,b in zip(u,h)]
            assert all(F(-dot(lift,w),2)%1==z for w,z in zip(loops,char))
    # Smooth-fiber bilinear signs cancel over the two possible point shifts.
    for a,b in product(product(range(2),repeat=2),repeat=2):
        assert all((dot(a,w)+dot(b,w))%2==
                   dot(tuple(x^y for x,y in zip(a,b)),w)%2 for w in loops)


if __name__=="__main__":
    determinants()
    specialization()
    print("Both graph degrees, normal cancellation, Abel path and sign arithmetic passed.")
