"""Exterior boost weights, block labels and the initial Stokes test."""
from fractions import Fraction as F
from itertools import combinations,product
from sympy import symbols,integrate,expand,diff


def wedge():
    for D,p in [(10,2),(11,4)]:
        weights={frozenset(b):int(0 in b)-int(1 in b) for b in combinations(range(D),p)}
        total=0
        for a,i in weights.items():
            for b,j in weights.items():
                if a&b:
                    continue
                total+=1
                assert min(i,j)<=0
                assert i+j in (-1,0,1)
            if i>0:
                assert 0 in a
        print(D,p,total,"ordered nonvanishing basis pairs")
    # The same boost reduction fails for products with no antisymmetry.
    assert weights[frozenset([0,2,3,4])]==1


def labels():
    # Four eight-dimensional blocks. Fixed subspace of all sign
    # conjugations is exactly their block algebra.
    signs=list(product([-1,1],repeat=4))
    dims=0
    for i,j in combinations(range(32),2):
        h=all(s[i//8]*s[j//8]==1 for s in signs)
        assert h==(i//8==j//8)
        dims+=h
    assert dims==4*28
    assert 8**2*F(1,4)==16
    assert 4*2==8
    for w in (16,8):
        q=(w,w,-w,-w)
        assert sum(q)==0 and abs(q[0])==w


def tests():
    t,z,r=symbols("t z r",positive=True)
    # Closed example current from a translating density with unit speed
    # along a line. The two cutoff derivatives recover the initial test.
    P=(1-(r-t)**2)**2
    assert expand(diff(P,t)+diff(P,r))==0
    chi=(1-r**2)**2*(1-t)**2*(1-z**2)
    bulk=integrate(P*(diff(chi,t)+diff(chi,r)),(r,-1,1),(t,0,1),(z,-1,1))
    start=integrate((P*chi).subs(t,0),(r,-1,1),(z,-1,1))
    assert bulk==-start and start>0
    # Physical time measure, and scale cancellation on annular boxes.
    W,N,V=symbols("W N V",positive=True)
    speed=N*W/V
    assert N*W/speed==V
    for a in range(1,10):
        for d in range(2,8):
            L=32*d
            assert (L//d)**(a+1)*d**(a+1)==L**(a+1)
        assert (a+4)*F(1,a+4)==1


if __name__=="__main__":
    wedge()
    labels()
    tests()
    print("Joint boost bound, invariant gauge blocks and initial-time Stokes signs passed.")
