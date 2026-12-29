"""Row restrictions for arbitrary braids and the global missing-label obstruction."""
from itertools import combinations,product
from collections import Counter
from frame import (sy,A,C,R,S,M,x,m,k,w,tt,Z,trans,theta,cliff,ev,integral,smith_normal_form)
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix

def null(M0):
    return DomainMatrix.from_Matrix(M0).convert_to(GF(5)).nullspace().to_Matrix().T

def rank5(M0):
    return M0.cols-null(M0).cols

b=M[:,[0,1,2,4]]*x[4:,0]+2*k
I=range(5)
B=[trans(S**j*b)[8:,:8] for j in I]
D={(i,j):B[i]*R**j-B[j]*R**i for i,j in product(I,repeat=2)}
A0=[D[0,j] for j in range(1,5)]
for i,j in product(I,repeat=2):
    assert D[i,j]==S.extract([0,3,5,6,9,10,12,15],[0,3,5,6,9,10,12,15])**i*D[0,(j-i)%5]
cl=sum(A0,sy.zeros(8))
N=sum((R**i for i in I),sy.zeros(8))
F=trans(theta+Z*b)[:,:8]*N
assert integral(F)
v=sy.Matrix([0,0,3,1])
line=sy.zeros(8,1).col_join(ev(cliff(A*v)*tt).T)%5
base=sy.zeros(8,1).col_join(ev(cliff(w)*5*Z*b).T)%5
assert not any((base[8:,:]-ev(cliff(A*m)*tt).T)%5)
assert rank5(line.row_join(base))==2

def matrix(a):
    return sum((t*U for t,U in zip(a,A0)),sy.zeros(8)).col_join(cl)
def scan():
    bad={}
    tested=0
    for a in product(I,repeat=3):
        if next((t for t in a if t),0)!=1:
            continue
        tested+=1
        K=null(matrix(a))
        if K.cols==0:
            continue
        bad[a]=K.cols
        first=a.index(1)
        # Test integral matrices for all lifts by independent Smith calculations.
        for t in product(I,repeat=2):
            h=list(t)
            h.insert(first,0)
            W=matrix([a0+5*t0 for a0,t0 in zip(a,h)])
            d=smith_normal_form(W,domain=sy.ZZ).diagonal()
            assert all(int(u)%25!=0 for u in d)
        if K.cols==2:
            assert rank5(line.row_join(F*K))==rank5(F*K)==1
        else:
            assert a==(1,4,2) and rank5(F*K)==2
    assert tested==31 and bad=={(0,1,1):2,(1,0,3):2,(1,1,4):2,
                                (1,2,0):2,(1,3,1):2,(1,4,2):4}
    print("31 row directions and all 150 exceptional Smith tests passed.")

edges=list(combinations(I,2))
def edge(i,j):
    return sy.eye(10)[edges.index(tuple(sorted([i,j]))),:]
def winding_checks():
    T=sy.Matrix.vstack(*(edge(i,(i+j)%5)-2*edge(i,(i+j+1)%5)+edge(i,(i+j+2)%5)
                         for i in I for j in (1,2)))
    W=sy.Matrix([[1,i+j,i*j] for i,j in edges])
    assert rank5(T)==7 and rank5(W)==3 and not any(T*W%5)
    q=sy.Matrix([[(i-e)*(j-e) for e in I] for i,j in edges])
    assert not any(q*sy.ones(5,1)%5)
    for e in I:
        L=sy.Matrix.vstack(*(edge(e,j) for j in I if j!=e))
        assert rank5(L*W)==2 and not any(L*q[:,e]%5)
        assert sum(t%5!=0 for t in q[:,e])==6
    for i,j in edges:
        assert not any(sum((W[edges.index(tuple(sorted([(i+a)%5,(j+a)%5]))),:]
                            for a in I),sy.zeros(1,3))%5)
    # A local four-way stabilizer with nonzero winding and screened exterior.
    s=sy.Matrix([1,4,3,0,4,0,2,2])
    assert not any((base+F*s)%5) and not any(cl*s%5)
    C0=sy.Matrix.hstack(*(sy.Matrix.vstack(*(D[i,j]*s if h==i else
                  D[j,i]*s if h==j else sy.zeros(8,1) for h in I)) for i,j in edges))
    assert not any(C0*q%5) and rank5(C0)==7
    print("Affine winding rows, zero norm and a screened four-strand local stabilizer passed.")

if __name__=="__main__":
    scan()
    winding_checks()
