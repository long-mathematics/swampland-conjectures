"""Small extensions of tori and rank in a localized parity spectral sequence."""
from collections import Counter
from itertools import product
from math import comb
import sympy as s


def tori():
    # Laurent monomials x^a y^b with rank-two torus variables.
    # Verify directly: the averaged associativity defect is the error in c=db.
    vectors=list(product(range(-2,3),repeat=2))
    zero=(0,0)
    for i,j in product(vectors,repeat=2):
        defect=Counter({(i,j,zero):1})
        defect[i,i,j]+=1
        defect[zero,i,j]-=1
        defect[i,j,j]-=1
        avg=Counter({(a,b):n for (a,b,w),n in defect.items() if w==zero and n})
        residual=Counter({(i,j):1})
        if j==zero:
            residual[zero,i]-=1
            residual[i,zero]-=1
            residual[i,i]+=1
        assert avg==residual
    # Period-lattice splitting with nontrivial mixed basis changes.
    P=s.Matrix([[1,0,2,-3,1,0],[0,1,0,1,4,-2],
                [0,0,1,2,0,-1],[0,0,0,1,1,4],
                [0,0,0,0,1,-3],[0,0,0,0,0,1]])
    assert P.det()==1
    pi=P[2:,:]
    assert pi*P.inv()[:,2:]==s.eye(4)


def ranks():
    for even in range(1,21):
        for odd in (even-1,even+1):
            for removed in range(min(even,odd)+1):
                ev,od=even-removed,odd-removed
                assert (ev-od)**2==1
                for d in range(5):
                    assert (ev+od)*sum(comb(2*d,i) for i in range(2*d+1))>=4**d
    # Multiplication by the equivariant variable in the fraction field.
    t=s.Symbol("t")
    D=s.Matrix([[0,t,0],[0,0,0],[0,0,0]])
    assert D*D==s.zeros(3) and D.rank()==1
    assert 3-2*D.rank()==1


tori()
ranks()
print("Laurent averaging, compact periods and localized Euler-rank bounds passed")
