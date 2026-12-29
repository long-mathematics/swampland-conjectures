"""Class-two circuit formula, the five-adic restriction, and the normal residues."""
from itertools import product
from collections import Counter
from frame import (sy, S, Sp, A, R, x, g, m, tt, ev, cliff, affine,
                   trans, integral)
from missing_label import b, rank5, null
from total_clutch import pi, N, graph
from normal_flux import base, n, beta
from zero_winding import cyc, words, collect, I, prod, equals

id8=sy.eye(8)
Lns=pi*N[:4,:]/5
T=sy.Matrix.hstack(*(ev(cliff(A[:,i])*tt).T for i in range(4)))
def rows(h):
    B=[trans(S**i*h)[8:,:8] for i in I]
    C=[B[0]*R**i-B[i] for i in range(1,5)]
    U=-Sp**4*C[0]
    V=-(Sp**4+Sp**3)*C[1]
    assert C[3]==U and C[2]==-Sp**3*C[1]
    assert (id8-Sp)*(U+V)==sum(C,sy.zeros(8))==B[0]*N
    return C,U,V

def word_power(t,v):
    return t*v if v>=0 else [-j for j in t[::-1]]*(-v)

def normal_word(r,s):
    return word_power([1,1],r-1)+word_power([2,1,1,-2],s-1)+cyc

def circuit(r,s,z):
    H=affine(trans(b),z.col_join(sy.zeros(8,1)))
    Y=[g**i*H*g**(-i) for i in I]
    C,U,V=rows(b)
    X=[]
    for i in I:
        v=sy.zeros(8,1)
        if i>=1:
            v+=(r-1)*Sp**(i-1)*C[0]*z
        if i>=2:
            v+=(s-1)*Sp**(i-2)*C[1]*z
        X.append(affine(sy.eye(16),sy.zeros(8,1).col_join(v))*Y[i])
    y=(N*z)[:4,:]
    c0=(r*U+s*V)*z
    P=prod(X)
    assert equals(P,affine(sy.eye(16),graph(y+m)+sy.zeros(8,1).col_join(c0)))
    J=words(normal_word(r,s))
    for i in I:
        # Collect the automorphism first to keep words short for high powers.
        a,q=collect(J[i])
        central=sum((q[j*(j-1)//2+k]*Sp**j*C[(k-j)%5-1]*z
                     for j in I for k in range(j)),sy.zeros(8,1))
        assert a==[int(t==(i+1)%5) for t in I]
        value=affine(sy.eye(16),sy.zeros(8,1).col_join(central))*X[(i+1)%5]
        assert equals(g*X[i]*g.inv(),value)==(i<4 or integral((id8-Sp)*c0))
    return P[:16,16]

def circuit_tests():
    for r,s in [(1,1),(0,0),(2,1),(1,2),(-1,2),(3,-1)]:
        for z in (sy.ones(8,1)/13,-x/5):
            circuit(r,s,z)
    # A structured example with equal all-pairs winding divisible by five.
    assert integral(circuit(5,5,-x/5))
    assert not integral(circuit(2,2,-x/5))
    print("Two winding numbers, cyclic closure and a screened five-turn example passed.")

def residue_tests():
    counts=Counter()
    for t in base:
        C,U,V=rows(beta(t))
        assert (U.det()-n(t)**4)%5==0
        if not n(t)%5:
            for a in product(I,repeat=3):
                if next((x for x in a if x),0)!=1:
                    continue
                block=sum((u*v for u,v in zip(a,C)),sy.zeros(8))
                proj=Lns*null(block.col_join(sum(C,sy.zeros(8))))%5
                assert rank5(proj)>rank5(proj[0,:])
            continue
        fixed=Lns*U.inv_mod(5)*T%5
        assert not any((fixed[0,:]-2*fixed[1,:])%5)
        for a in product(I,repeat=3):
            if next((x for x in a if x),0)!=1:
                continue
            c1,c2,c3=a
            # Coefficients of the row polynomial, in increasing degree.
            P=sy.Matrix([-c3,-c1,c2-c1])
            h0=sum((P[i]*Sp**i for i in range(3)),sy.zeros(8))
            block=sum((u*v for u,v in zip(a,C)),sy.zeros(8))
            assert (id8+Sp)*block==h0*U+(c3*id8-c2*Sp**2)*(U+V)
            K=null(block.col_join(sum(C,sy.zeros(8))))
            j=0 if sum(P)%5 else 1 if (P[1]+2*P[2])%5 else 2
            assert K.cols==2*j
            if j==1:
                proj=Lns*K%5
                assert rank5(proj)==1 and not any((proj[0,:]-2*proj[1,:])%5)
            if j==2:
                assert a==(1,4,2)
            counts[j]+=1
    assert counts=={0:500,1:100,2:20}
    print("20 normal residues and five exceptions by 31 row directions passed.")

if __name__=="__main__":
    circuit_tests()
    residue_tests()
