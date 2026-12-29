"""Explicit collision, two real splittings, involution and rank checks."""
from sympy import Matrix, eye, zeros, symbols, diff, groebner, Poly, expand
from math import prod

x,y,s,t,z=symbols("x y s t z")
G=groebner([y-x**4,y**4],y,x,order="lex")
assert G.reduce(x**16)[1]==0 and G.reduce(x**15)[1]!=0
# Local section on the resolution. x1=t z, so the spare normal derivative is t^2.
F=s*(y-x**4)+t*(y**4+t*z)
assert diff(F,y).subs({x:0,y:0,z:0})==s
assert diff(F,z)==t**2
Q=(x*x-1)*(x*x-9)
for B,swaps in [((0,1,2,3),0),((0,1,2,10),1)]:
    f=Poly(expand(prod(Q-b for b in B)),x)
    assert f.degree()==16 and f.gcd(f.diff()).degree()==0
    assert len(f.intervals())==16-2*swaps
    perm=eye(16)
    if swaps:
        perm.row_swap(14,15)
    # Difference basis e_i-e_0, including the sign from orientation reversal.
    E=Matrix.hstack(*(eye(16).col(i)-eye(16).col(0) for i in range(1,16)))
    K=(-perm*E)[1:,:]
    assert E*K==-perm*E and K*K==eye(15)
    assert (K+eye(15)).rank()==swaps
    assert (K-eye(15)).rank()==15-swaps
    if swaps:
        d=eye(15).col(14)
        assert (K*d).row_join(d).rank()==2
    detect=87*sum(int((K+sign*eye(15)).rank()>0) for sign in (-1,1))
    assert 174-detect==(87 if not swaps else 0)
    assert 87*swaps+87*(15-swaps)==1305
# Test an involution with nontrivial integral gluing across eigenspaces as well.
C=Matrix([[1,1],[0,-1]])
J=Matrix([[0,1],[-1,0]])
assert C.T*J*C==-J and C**2==eye(2)
q=Matrix([[2,1]])
assert q*C==q and q*(eye(2)-C)==zeros(1,2)
print("Length-16 collision, 16/14 real counts, signed boundary actions and visibility passed.")
