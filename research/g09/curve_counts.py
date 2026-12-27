"""Genus-zero invariants of X=[P1|1 1; P4|4 1] from the I-function: exact rational truncated series."""
from fractions import Fraction as Fr
from math import factorial
M1,M2=9,2
R=[(i,j) for i in (0,1) for j in range(4) if i+j<=3]
def rm(a,b):
    o={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if i+k<2 and i+j+k+l<=3: o[i+k,j+l]=o.get((i+k,j+l),0)+x*y
    return o
def lin(c,a,b): return {(0,0):Fr(c),(1,0):Fr(a),(0,1):Fr(b)}
def rinv(a):
    c=a[0,0]; y={k:-v/c for k,v in a.items() if k!=(0,0)}; s={(0,0):Fr(1)}; t=dict(s)
    for _ in range(3):
        t=rm(t,y)
        for k,v in t.items(): s[k]=s.get(k,0)+v
    return {k:v/c for k,v in s.items()}
def poch(a,b,n):
    e={(0,0):Fr(1)}
    for k in range(1,n+1): e=rm(e,lin(k,a,b))
    return e
def sm(A,B):
    o={}
    for (n,m),x in A.items():
        if x:
            for (k,l),y in B.items():
                if y and n+k<=M1 and m+l<=M2: o[n+k,m+l]=o.get((n+k,m+l),0)+x*y
    return o
def add(A,B,c=1):
    o=dict(A)
    for k,v in B.items(): o[k]=o.get(k,0)+c*v
    return o
I={r:{} for r in R}
for m in range(M2+1):
    f=poch(0,1,m); f2=rm(f,f); f5=rm(rm(f2,f2),f)
    for n in range(M1+1):
        g=poch(1,0,n); c=rm(rm(poch(1,4,4*m+n),poch(1,1,n+m)),rinv(rm(rm(g,g),f5)))
        for r,v in c.items(): I[r][n,m]=v
def sinv(A):
    y={k:-v for k,v in A.items() if k!=(0,0)}; s={(0,0):Fr(1)}; t=dict(s)
    for _ in range(M1+M2): t=sm(t,y); s=add(s,t)
    return s
def sexp(A):
    s={(0,0):Fr(1)}; t=dict(s)
    for k in range(1,M1+M2+1): t={a:v/k for a,v in sm(t,A).items()}; s=add(s,t)
    return s
W=sinv(I[0,0]); g1=sm(I[1,0],W); g2=sm(I[0,1],W)
J11=add(sm(I[1,1],W),sm(g1,g2),-1); J02=add(sm(I[0,2],W),sm(g2,g2),Fr(-1,2))
q1=sm({(1,0):Fr(1)},sexp(g1)); q2=sm({(0,1):Fr(1)},sexp(g2))
def solve(F):
    P1=[{(0,0):Fr(1)}]
    for _ in range(M1): P1.append(sm(P1[-1],q1))
    P2=[{(0,0):Fr(1)}]
    for _ in range(M2): P2.append(sm(P2[-1],q2))
    N={}
    for m in range(M2+1):
        for n in range(M1+1):
            c=F.get((n,m),0); N[n,m]=c
            if c: F=add(F,sm(P1[n],P2[m]),-c)
    return N
# (degree-two part of J).J_i = sum d_i N_d q^d ;  J1.(..)=4 J02 , J2.(..)=5 J02+4 J11
A=solve({k:4*v for k,v in J02.items()}); B=solve(add({k:5*v for k,v in J02.items()},{k:4*v for k,v in J11.items()}))
gw={}
for (n,m) in A:
    if n: gw[n,m]=A[n,m]/n; assert B[n,m]==m*gw[n,m],(n,m)
    elif m: gw[n,m]=B[n,m]/m; assert A[n,m]==0
gv={}
for (n,m) in sorted(gw):
    gv[n,m]=gw[n,m]-sum(gv[n//k,m//k]*Fr(1,k**3) for k in range(2,max(n,m)+1) if n%k==0 and m%k==0)
for m in range(M2+1): print('d2 =',m,':',[int(gv[n,m]) if gv.get((n,m),Fr(0)).denominator==1 else gv[n,m] for n in range(M1+1) if (n,m) in gv],' sum over d1:',sum(gv.get((n,m),0) for n in range(M1+1)))
