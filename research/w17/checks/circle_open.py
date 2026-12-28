"""Intersection lattices, the sharp radius and spectator gap bounds."""
from fractions import Fraction as F
from itertools import product
from circle_frame import (I,O,mat,sy,R5,U,c,base,cf,chi,chi0,e,f,V,T,L5,
                          W,dot)
from frame import K,A,C


def annihilator(b):
    return sy.Matrix.hstack(*[c(mat(10,j))*b for j in range(10)])


def gluing():
    t=sy.Symbol("t")
    assert R5.charpoly(t).as_expr().expand()==((t-1)**6*sum(t**j for j in range(5))).expand()
    for a in [chi,chi0]:
        b=cf*base(a)
        P=annihilator(b)
        Q=annihilator(U.inv()*b)
        assert P.rank()==Q.rank()==5
        for j in range(1,5):
            for Y,u in [(P,f),(Q,T.inv()*f)]:
                Z=Y.col_join(Y*R5**j)
                assert Z.rank()==9 and Z*u==O(64,1)
                assert dot(u,u)==0
    print("Each image intersection is exactly the stated line on both sides.")


def radius():
    r=sy.Symbol("R",positive=True)
    basis=K.row_join(A)
    metric=sy.diag(basis.inv().T*sy.diag(C,C)*basis.inv(),r**2,r**-2)
    assert metric*L5*metric==L5
    assert (metric.subs(r,1)).is_positive_definite
    v=T.inv()*f
    assert v==f-V+e and dot(v,W)==-4
    assert sy.expand((v.T*metric*v)[0]-(r+1/r)**2)==0
    assert sy.simplify((r+1/r)**2-4-(r-1/r)**2)==0
    assert F(1,10)-F(2,5)**2/4==F(3,50)
    print("The free-frame radius bound is attained at R=1. All gaps remain negative.")


def two():
    def rep(a):
        return F((a+2)%5-2,5)
    maximum=F(0)
    for a,b in product(range(5),repeat=2):
        # Both reduced basis lengths are >=2 if both phases are nonzero.
        # If one phase vanishes, only the other length occurs in the numerator.
        def bound(j):
            x,y=abs(rep(j*a)),abs(rep(j*b))
            return (x*x+x*y+y*y)/3
        gap=min(bound(1),bound(2))
        maximum=max(maximum,gap)
        assert gap<F(1,10)
    assert maximum==F(7,75)
    assert F(1,10)-maximum==F(1,150)
    print("All 25 pairs give a squared mass at most -1/150 in some relative sector.")


if __name__=="__main__":
    gluing()
    radius()
    two()
