"""Exact local checks for the W17 capacity argument. Standard library."""
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from math import factorial
from check_w24 import S, e8roots2

def contractions():
    # A form with unit component in one orthonormal multi-index.
    # Compute from all ordered components with their factorials.
    count = 0
    for p in (2,3):
        for I in combinations(range(10),p):
            signed = Q()
            diag = [Q() for _ in range(10)]
            for J in permutations(I):
                signed += Q((-1)**(0 in J),factorial(p))
                diag[J[0]] += Q((-1)**(0 in J[1:]),factorial(p-1))
            assert sum(diag[1:])-diag[0]==p*signed
            coeff = Q(1,2) if p==3 else Q(1)
            # Scalar source = dilaton source before trace minus metric trace.
            L_u=(Q(1,2) if p==3 else 1)*signed-coeff*(sum(diag[1:])-diag[0])
            L_A=coeff*diag[0]
            assert L_u==-signed
            assert 4*L_A-L_u==(3 if p==2 and 0 in I else 1)
            count += 1
    for k,b in [(6,1),(2,0)]:
        T=[Q(1-b,2)]+[Q(b-1,2)]*(k-1)+[Q(b,2)]*(10-k)
        s=b+T[0]-sum(T[1:])
        assert 4*T[0]-s==1
    print(count,"electric/magnetic components and both tension signs passed")

def curvature():
    # Every curvature component missed by testing 9-p independent directions
    # is in Sym^2(Lambda^2 R^p). Check injectivity of Ricci on this part.
    for p in (2,3,4):
        pairs=list(combinations(range(p),2))
        basis=list(combinations(range(len(pairs)),2))+[(a,a) for a in range(len(pairs))]
        def R(i,j,k,l):
            if i==j or k==l: return [0]*len(basis)
            a,b=[pairs.index(tuple(sorted(pair))) for pair in [(i,j),(k,l)]]
            x=[0]*len(basis)
            x[basis.index(tuple(sorted((a,b))))]=(-1)**((i>j)+(k>l))
            return x
        def add(rows):return list(map(sum,zip(*rows)))
        A=[add([R(i,j,i,l) for i in range(p)]) for j,l in product(range(p),repeat=2)]
        A.extend(add([R(i,j,k,l),R(i,k,l,j),R(i,l,j,k)]) for i,j,k,l in combinations(range(p),4))
        rank=0
        for j in range(len(basis)):
            pivot=next((i for i in range(rank,len(A)) if A[i][j]),None)
            if pivot is None:continue
            A[pivot],A[rank]=A[rank],A[pivot]
            v=A[rank]
            for i in range(rank+1,len(A)):
                if A[i][j]: A[i]=[v[j]*a-A[i][j]*b for a,b in zip(A[i],v)]
            rank+=1
        kernel=len(basis)-rank
        assert kernel=={2:0,3:0,4:10}[p]
        print("p =",p,"undetected algebraic curvature dimension",kernel)

def characters():
    E=e8roots2()
    roots=[r+(0,)*8 for r in E]+[(0,)*8+r for r in E]
    rr=((1,-1)+(0,)*14,(0,0,1,1,2)+(0,)*11)
    for model,rows,n in [('RR',rr,2),('W24',S,3)]:
        def value(r,s):
            d=sum(a*b for a,b in zip(r,s))
            assert d%2==0
            return (d//2)%3
        chars={tuple(value(r,s) for s in rows) for r in roots}
        assert len(chars)==3**len(rows)
        sites=[]
        for labels in product(range(3),repeat=n):
            v=tuple(sum(a*b for a,b in zip((1,)+labels,col)) for col in zip(*rows))
            sites.append(v)
            for r in roots:
                if not value(r,v):
                    a=tuple(value(r,s) for s in rows)
                    assert (a[0]+sum(x*y for x,y in zip(a[1:],labels)))%3==0
        for r in roots:
            c=tuple(value(r,s) for s in rows)
            detected=sum(value(r,v)!=0 for v in sites)
            assert detected==(2*3**(n-1) if any(c[1:]) else len(sites) if c[0] else 0)
        print(model,len(chars)-1,"nonzero classes detected on",len(sites),"sites collectively")

def run():
    contractions()
    curvature()
    characters()

if __name__=='__main__':
    run()
