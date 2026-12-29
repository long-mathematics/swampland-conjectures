"""Projected K3 spin traces. Direct theta products over the rationals."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd
from collections import defaultdict

# At each generator-fixed point, one representative of the eigenvalue pair.
exponents={2:[1]*8,3:[1]*6,4:[1]*4,5:[1,1,2,2],6:[1,1],7:[1,2,3],8:[1,3]}
chi={d:len(row) for d,row in exponents.items()}
chi[1]=24


@lru_cache(None)
def divs(n):
    return [x for x in range(1,n+1) if not n%x]


@lru_cache(None)
def units(d):
    return [u for u in range(1,d+1) if gcd(u,d)==1]


@lru_cache(None)
def orbits(N):
    x={}
    for l in divs(N):
        left=chi[N//l]-sum(r*z for r,z in x.items() if not l%r)
        assert left%l==0 and left>0
        x[l]=left//l
    return x


def trace(N,h,w,T):
    assert T>0 and (T-h*w)%N==0
    A=B=0
    for l,x in orbits(N).items():
        if w%l:
            continue
        d=N//l
        if h%d==0:
            A+=x
        for u in units(d):
            for r in divs(T//l):
                if (r*u-h)%d==0 and (T//l//r-u*(w//l))%d==0:
                    B+=Q(r*x,len(units(d)))
    assert B>0 and (A>0)==(T%N==0)
    return A,B


# Ring variables are q^(1/N), D=y+y^-1-2 and an Nth root. For the identity
# theta products initially use q^(1/2). All operations are exact.
def mult(P,L,N,terms):
    out=P.copy()
    for m,j,t,v in terms:
        for (a,b,c),x in P.items():
            if a+m<=L:
                key=(a+m,b+j,(c+t)%N)
                out[key]=out.get(key,0)+x*v
    return {i:x for i,x in out.items() if x}


def R(P,L,N,m,b):
    # theta quotient factor at t=zeta^b q^(m/N): 1-D*t/(1-t)^2
    if m:
        return mult(P,L,N,((m*r,1,b*r,-r) for r in range(1,L//m+1)))
    d=N//gcd(N,b)
    assert d>1
    return mult(P,L,N,((0,1,b*r,Q(-r*(d-r),2*d)) for r in range(1,d)))


def external(P,L,N):
    # product over positive n of R(q^n)^(-2)
    for m in range(N,L+1,N):
        P=mult(P,L,N,((m*r,j,0,(j+1)*comb(r+j-1,2*j-1))
                       for r in range(1,L//m+1) for j in range(1,r+1)))
    return P


@lru_cache(None)
def identity(K):
    L=2*K
    # 8*(theta2(z)^2/theta2(0)^2+theta3 ratio squared+theta4 ratio squared).
    out=defaultdict(int)
    for parity,b in ((0,1),(1,1),(1,0)):
        P={(0,0,0):8}
        if not parity:
            P[0,1,0]=2
        for m in range(1 if parity else 2,L+1,2):
            for _ in range(2):
                P=R(P,L,2,m,b)
        for (t,j,c),x in P.items():
            out[t,j]+=(-1)**c*x
    assert all(t%2==0 or x==0 for (t,j),x in out.items())
    return {(t//2,j):x for (t,j),x in out.items() if x}


def local(N,k,s,u,L):
    # Common fixed points calculated separately for every insertion s.
    P={(0,0,0):1}
    a=u*k%N
    for m in range(a,L+1,N):
        P=R(P,L,N,m,u*s)
    for m in range(N-a,L+1,N):
        P=R(P,L,N,m,-u*s)
    return P


@lru_cache(None)
def mobius(n):
    if n==1:
        return 1
    return -sum(mobius(r) for r in divs(n) if r<n)


@lru_cache(None)
def root_mean(N,c):
    return Q(sum(j*mobius(N//j) for j in divs(gcd(N,c))),len(units(N)))


def products(N,k,L):
    terms={}
    for s in range(N):
        F=defaultdict(int)
        d=N//gcd(N,k,s)
        if d==1:
            for (t,j),x in identity(L//N).items():
                F[N*t,j,0]+=x
        else:
            for u in set(exponents[d]):
                for key,x in local(N,k,s,u,L).items():
                    F[key]+=x*exponents[d].count(u)
        terms[s]=external(dict(F),L,N)
    return terms


def project(N,h,terms):
    # Average primitive root evaluations. Galois conjugation permutes s.
    P=defaultdict(Q)
    for s,F in terms.items():
        for (t,j,c),x in F.items():
            P[t,j]+=x*root_mean(N,(c-h*s)%N)/N
    assert all(x.denominator==1 for x in P.values())
    return {key:int(x) for key,x in P.items() if x}


def assemble(N,h,w,L):
    # y^r+y^(-r) by the Chebyshev recurrence in D
    T=[[2],[2,1]]
    for i in range(2,L//N+1):
        c=[0]*(i+1)
        for j,x in enumerate(T[-1]):
            c[j]+=2*x
            c[j+1]+=x
        for j,x in enumerate(T[-2]):
            c[j]-=x
        T.append(c)
    P=defaultdict(int)
    P[0,0]=sum(v for l,v in orbits(N).items() if w%l==0 and h%(N//l)==0)
    P[0,1]=2*int(w%N==0 and h%N==0)
    for t in range(1,L+1):
        if (t-h*w)%N:
            continue
        A,B=trace(N,h,w,t)
        P[t,1]-=2*B
        if A:
            for r in divs(t//N):
                for j,v in enumerate(T[r]):
                    P[t,j+1]+=A*r*v
    return {key:x for key,x in P.items() if x}


if __name__=="__main__":
    cases=0
    for N in range(1,9):
        for k in range(N):
            L=N*(12 if N==6 and k in (0,3) else 4)
            terms=products(N,k,L)
            for h in range(N):
                made=project(N,h,terms)
                want=assemble(N,h,k,L)
                assert made==want,(N,k,h,made,want)
                cases+=1
                if (N,h,k) in ((6,3,0),(6,0,3)):
                    assert made.get((72,1),0)==0 and made[72,13]==48
                if (N,h,k)==(8,4,4):
                    assert made.get((8,1),0)==0 and made[8,2]>0
    print("Direct equivariant theta products match all",cases,"twist/projection pairs.")
