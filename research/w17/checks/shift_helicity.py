"""Local valuation factors, first exceptional levels and parity insertion."""
from math import gcd
from fractions import Fraction as Q
from shift_spin import divs, orbits, trace, products, project, units


def vp(p,x):
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n


def local(p,e,i,a,b,V):
    j=e-i
    u,v=min(a,j),min(b-i,j)
    L=(p**(V+1)-1)//(p-1) if a>=j else 0
    R=Q(sum(p**rho for rho in range(j+V+1)
            if min(rho,j)==u and min(j+V-rho,j)==v),len(units(p**(j-min(u,v)))))
    return L,R


def formula(N,H,W,M):
    M0=M
    f=0
    primes=[p for p in (2,3,5,7) if N%p==0]
    for p in primes:
        M0//=p**vp(p,M0)
    for l,x in orbits(N).items():
        if W%l:
            continue
        left=right=1
        for p in primes:
            L,R=local(p,vp(p,N),vp(p,l),vp(p,H),vp(p,W),vp(p,M))
            left*=L
            right*=R
        f+=x*(left-right)
    return 2*f*sum(divs(M0))


tables={
    4:{(1,4):[-8]*3,(2,2):[-20,-4,-4],(2,4):[4,-12,-12],(4,4):[12,28,28]},
    8:{(1,8):[-4]*3,(2,4):[-10,-2,-2],(2,8):[2,-6,-6],
       (4,4):[0,-20,-4],(4,8):[4,8,-8],(8,8):[8,20,36]}
}
for N in (4,8):
    for (H,W),row in tables[N].items():
        for V in range(8):
            assert (formula(N,H,W,2**V)==formula(N,W,H,2**V)
                    ==row[min(V,2)])
for p in (2,3,5,7):
    for V in range(13):
        for a,b in ((0,1),(1,0),(1,1)):
            L,R=map(sum,zip(*(local(p,1,i,a,b,V) for i in range(b+1))))
            assert L==(a+b)*(p**(V+1)-1)//(p-1)
            assert L-R==(1 if a==b else Q(-1,p-1))


def exceptions(N,H,W,M):
    return (N==1 or (N==8 and H==W==4 and M%2) or
            (N==6 and {H,W}=={3,6} and (vp(2,M),vp(3,M)) in {(0,0),(2,1)}))


cases=0
for N in range(1,9):
    for h in range(N):
        for w in range(N):
            H,W=gcd(N,h),gcd(N,w)
            for T in range(1,40*N+1):
                if (T-h*w)%N:
                    continue
                A,B=trace(N,h,w,T)
                cases+=1
                if T%N:
                    assert A==0 and 2*B>=1
                    continue
                M=T//N
                J=2*A*sum(divs(M))-2*B
                assert J==formula(N,H,W,M)
                assert (J==0)==bool(exceptions(N,H,W,M)),(N,h,w,M)
                if H==W==N and N>1:
                    assert J>0

# Extract the parity coefficient from exact theta products at y=-1.
def multiply(P,n,b,K):
    return [P[i]+(b*P[i-n] if i>=n else 0) for i in range(K+1)]


def parity(N,h,k,K):
    co=project(N,h,products(N,k,N*K))
    G=[1]+[0]*K
    for n in range(1,K+1):
        for _ in range(8):
            G=multiply(G,n,1,K)
            for i in range(n,K+1):
                G[i]+=G[i-n]
    U=[sum(c*(-4)**j for (t,j),c in co.items() if t==n*N) for n in range(K+1)]
    for n in range(1,K+1):
        A,B=trace(N,h,k,N*n)
        assert U[n]==8*(B-A*sum((-1)**r*r for r in divs(n)))
    return [sum(G[i]*U[n-i] for i in range(n+1)) for n in range(K+1)]


for N,h,k in ((1,0,0),(6,3,0),(6,0,3),(8,4,4)):
    p=parity(N,h,k,12)
    assert all(v>0 for v in p)
    print("Parity",N,h,k,"levels 0,1,12:",p[0],p[1],p[-1])
print("Exact local, zero and parity checks across",cases,"projected levels passed.")
