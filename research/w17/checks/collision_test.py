"""A Burau obstruction and a complete small-modulus test of proper nested twists."""
from frame import (sy,A,C,M,S,R,x,w,k,m,rho,tt,Z,theta,integral,trans,cliff,ev)
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF
from itertools import combinations,product
from collections import Counter

def burau():
    t=sy.symbols('t')
    for n in range(2,6):
        gens=[]
        for i in range(n-1):
            P=sy.eye(n)
            P[i:i+2,i:i+2]=sy.Matrix([[1-t,t],[1,0]])
            gens.append(P)
        a=sy.ones(n,1)
        b=sy.Matrix([[t**j for j in range(n)]])
        T=sy.eye(n)
        for i,P in enumerate(gens):
            assert P*a==a and (b*P-b).applyfunc(sy.expand).is_zero_matrix
            for j,Q in enumerate(gens):
                if j<i:
                    F=P*Q*P-Q*P*Q if j==i-1 else P*Q-Q*P
                    assert F.applyfunc(sy.expand).is_zero_matrix
            T=T*P
        assert (T**n-t**n*sy.eye(n)-(1-t)*a*b).applyfunc(sy.expand).is_zero_matrix
        if n==5:
            assert (b*a)[0]==sy.cyclotomic_poly(5,t)
            W=T.subs(t,1)-sy.eye(5)
            assert W**4%5!=sy.zeros(5) and W**5%5==sy.zeros(5)
    print("Unreduced Burau full twists and the length-five Jordan block passed.")

b=M[:,[0,1,2,4]]*x[4:,0]+2*k
B=[trans(S**j*b)[8:,:8] for j in range(5)]
D={(i,j):B[i]*R**j-B[j]*R**i for i,j in product(range(5),repeat=2)}
for i,j in combinations(range(5),2):
    assert abs(D[i,j].det())==256 and integral(16*D[i,j].inv())
N=sum((R**j for j in range(5)),sy.zeros(8))
F=trans(theta+Z*b)[:,:8]*N
assert integral(F)
pi=sy.Matrix.vstack(rho.T*C,m.T*C)
v=sy.Matrix([0,0,3,1])
assert list(pi*v%5)==[1,3] and list(pi*m%5)==[0,4]
def embed(y):
    return sy.zeros(8,1).col_join(ev(cliff(A*y)*tt).T)%5
line=embed(v)
assert line!=sy.zeros(16,1)
assert not any((j*line-embed(m))%5==sy.zeros(16,1) for j in range(5))
assert integral((ev(cliff(w)*5*Z*b).T-embed(m)[8:,:])/5)

# A full twist on J acts by the cluster product on its meridians.
clusters=[frozenset(a) for r in (2,3,4) for a in combinations(range(5),r)]
def twist(J):
    return sy.Matrix.vstack(*[sum((D[i,j] for j in J),sy.zeros(8)) if i in J
                              else sy.zeros(8) for i in range(5)])
mat={a:twist(a) for a in clusters}
rows={a:[[int(b)%5 for b in r] for r in X.tolist()] for a,X in mat.items()}

def rank5(M0):
    # Row elimination, returning as soon as all columns have pivots.
    piv={}
    for v0 in M0:
        v0=[j%5 for j in v0]
        for j in range(len(v0)):
            if not v0[j]:
                continue
            if j not in piv:
                f=pow(v0[j],-1,5)
                piv[j]=[(f*t)%5 for t in v0]
                break
            v0=[(t-v0[j]*u)%5 for t,u in zip(v0,piv[j])]
        if len(piv)==len(v0):
            break
    return len(piv)

def kernel(L):
    return DomainMatrix.from_Matrix(L).convert_to(GF(5)).nullspace().to_Matrix()

def exception(fam,weights):
    D0=sum((t*mat[J] for J,t in zip(fam,weights)),sy.zeros(40,8))
    K=kernel(D0).T
    L=kernel(D0.T)
    assert K.shape==(8,2) and L.shape==(34,40)
    assert not any((D0*K)%5) and not any((L*D0)%5)
    assert any((F*K)%5)
    for u in (F*K).columnspace():
        assert u%5 in [j*line%5 for j in range(5)]
    # A primitive solution mod 25 would give a kernel for the residual 34 x 2 map.
    assert integral(D0*K/5)
    W=L*(D0*K/5)
    Z0=[L*mat[J]*K for J in fam[1:]]
    for lifts in product(range(5),repeat=len(Z0)):
        Z1=sum((t*M1 for M1,t in zip(Z0,lifts)),W)
        assert rank5([[int(a),int(b)] for a,b in Z1.tolist()])==2

def scan():
    total=Counter()
    bad=Counter()
    for n in (1,2,3):
        for fam in combinations(clusters,n):
            if any(I&J and not (I<=J or J<=I) for I,J in combinations(fam,2)):
                continue
            # Include all zero coordinates, even those preceding the first unit.
            for coeff in product(range(5),repeat=n):
                pivot=next((j for j,a in enumerate(coeff) if a),None)
                if pivot is None or coeff[pivot]!=1:
                    continue
                total[n]+=1
                Z1=([sum(v*w for v,w in zip(col,coeff)) for col in zip(*block)]
                    for block in zip(*(rows[J] for J in fam)))
                r=rank5(Z1)
                if r!=8:
                    assert r==6
                    bad[n]+=1
                    exception(fam[pivot:]+fam[:pivot],coeff[pivot:]+coeff[:pivot])
    assert total=={1:25,2:630,3:3255} and bad=={2:10,3:35}
    print("3910 normalized patterns. All 45 rank-six cases pass every lift modulo 25.")

if __name__=="__main__":
    burau()
    scan()
