"""Independent charge, deformation and anomaly tests for the 6+10 split."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

def complex_lie_rank(n):
    # Specialize Z[i] to F_101 via i->10. Full rank here certifies full
    # rank over C. Generate Lie brackets with the original generators.
    p, d = 101, 2*n
    basis={}
    queue=[]
    def admit(a):
        v={i:x%p for i,x in a.items() if x%p}
        while v:
            k=min(v)
            if k not in basis:
                inv=pow(v[k],-1,p)
                basis[k]={i:(x*inv)%p for i,x in v.items()}
                queue.append(basis[k])
                return
            c=v[k]
            for j,b in basis[k].items():
                w=(v.get(j,0)-b*c)%p
                if w:
                    v[j]=w
                elif j in v:
                    del v[j]
    def bracket(a,b):
        answer={}
        for (i,j),v in a.items():
            for (k,l),w in b.items():
                if j==k:
                    answer[i,l]=answer.get((i,l),0)+v*w
                if l==i:
                    answer[k,j]=answer.get((k,j),0)-v*w
        return answer
    # sl2 generators tensored with identity and three Hermitian matrices.
    Id={(i,i):1 for i in range(n)}
    D={(i,i):i+1 for i in range(n)}
    J={(i,j):1 for i,j in product(range(n),repeat=2)}
    A={(0,1):10,(1,0):-10}
    upper={(0,1):1}
    lower={(1,0):1}
    gens=[]
    for t,g in product((Id,D,J,A),(upper,lower)):
        mat={(n*i+k,n*j+l):x*y for (i,j),x in g.items() for (k,l),y in t.items()}
        admit(mat)
        gens.append(mat)
    # Iteration uses all vectors appended during the loop.
    for a in queue:
        for g in gens:
            admit(bracket(a,g))
    assert len(basis)==d*d-1
    return len(basis)


def geometry():
    # Quartic h^2=4, c2(E)=4, projective instanton 3.
    k=4-F(4,4)
    assert 4*k-6==6
    r,s=6,10
    a,b=k*r//2,k*s//2
    assert a+b==24
    def su(n,k):
        return n*k-(n*n-1)
    def wedge(n,k):
        return (n-2)*k-n*(n-1)
    common=s*a+r*b-2*r*s
    matter={(1,0):common,(0,1):common,(1,1):wedge(r,a),(1,-1):wedge(s,b)}
    assert matter=={(1,0):60,(0,1):60,(1,1):6,(1,-1):30}
    assert 20+su(r,a)+su(s,b)+sum(matter.values())==246
    assert 20+su(16,24)+wedge(16,24)==245
    assert su(16,24)-su(r,a)-su(s,b)==common-1
    return matter


def lattice(matter):
    # h and b are the cocharacters for the two circle generators.
    h=(F(1,2),)*16
    b=h[:6]+tuple(-x for x in h[6:])
    dot=lambda v,w:sum(x*y for x,y in zip(v,w))
    generators=(h,b)
    k=[[dot(x,y) for y in generators] for x in generators]
    assert k==[[4,-1],[-1,4]]
    # All adjoint roots and multiplicities before the bundle projection.
    roots={}
    for i,j in combinations(range(16),2):
        for s,t in product((-1,1),repeat=2):
            pair=tuple(s*x[i]+t*x[j] for x in generators)
            roots[pair]=roots.get(pair,0)+1
    assert roots[0,0]==6*5+10*9
    assert all(roots[p]==roots[tuple(-x for x in p)] for p in matter)
    assert [roots[p] for p in matter]==[60,60,15,45]
    # Independent count of integral spinor charges by sign choices.
    for signs in product((-1,1),repeat=16):
        if sum(signs)%4==0:
            assert (sum(signs[:6])-sum(signs[6:]))%4==0
    for i,j in product(range(2),repeat=2):
        assert sum(n*q[i]*q[j] for q,n in matter.items())==24*k[i][j]
    for i,j,l,m in product(range(2),repeat=4):
        lhs=sum(n*q[i]*q[j]*q[l]*q[m] for q,n in matter.items())
        assert lhs==2*(k[i][j]*k[l][m]+k[i][l]*k[j][m]+k[i][m]*k[j][l])
    assert dot(h,b)/dot(h,h)==-F(1,4)
    assert all((sum(b[i]*s for i,s in zip(I,S))) in (-1,0,1)
               for I in combinations(range(16),2) for S in product((-1,1),repeat=2))
    for n in range(-100,101):
        if n%4==0 or n%2==1:
            level=F(n*n-n%2,8)
            assert level.denominator==1 and 0<=level<=F(n*n,8)
        assert (n*dot(h,b)/4).denominator==4//gcd(n,4)
        # Minimize the flat D16+ grade by distributing 2n units.
        def grade(shift):
            a,r=divmod(2*n-16*shift,16)
            return ((16-r)*(a+shift)**2+r*(a+1+shift)**2)/2
        margin=min(grade(F(0)),grade(F(1,2)))-F(n*n,8)
        assert margin==(0,F(7,8),F(3,2),F(7,8))[n%4]


if __name__=="__main__":
    print("Lie ranks:",[complex_lie_rank(n) for n in (3,5,8)])
    lattice(geometry())
    print("Split and recombined indices, two anomaly polynomials, quarter and spectral flow passed.")
