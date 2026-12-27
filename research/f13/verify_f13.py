"""Checks for F13 and F14 in exact rational arithmetic. Standard library only.

For an integral charge q in the interior of the dual cone, find rational A, B in one Kaehler cone
(or on one flop wall) with A.B = q. Intersection numbers are from arXiv:2108.08309 (section 7.1)
and arXiv:2212.10573 (appendices C.2 and C.5).
"""
from fractions import Fraction as Q
from math import gcd, sqrt
import random
random.seed(13)
def tensor(n,entries):
    K=[[[Q(0)]*n for _ in range(n)] for _ in range(n)]
    for (i,j,k),v in entries.items():
        for p in {(i,j,k),(i,k,j),(j,i,k),(j,k,i),(k,i,j),(k,j,i)}: K[p[0]][p[1]][p[2]]=Q(v)
    return K
def prod(K,a,b):
    n=len(a); return [sum(K[i][j][k]*a[j]*b[k] for j in range(n) for k in range(n)) for i in range(n)]
def solve(K,a,q):                                                    # B with A.B=q
    n=len(a); M=[[sum(K[i][j][k]*a[k] for k in range(n)) for j in range(n)]+[Q(q[i])] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
def lcm(a,b): return a*b//gcd(a,b)
def newton(K,q,t0):                                                  # floating root of L^2=q, followed from t0
    n=len(q); t=list(t0); base=[float(x) for x in prod(K,[Q(x) for x in t0],[Q(x) for x in t0])]
    KF=[[[float(x) for x in r] for r in m] for m in K]
    for s in range(1,121):
        H=[b+(z-b)*s/120 for b,z in zip(base,q)]
        for _ in range(6):
            P=[sum(KF[i][j][k]*t[j]*t[k] for j in range(n) for k in range(n)) for i in range(n)]
            M=[[2*sum(KF[i][j][k]*t[k] for k in range(n)) for j in range(n)]+[H[i]-P[i]] for i in range(n)]
            for c in range(n):
                p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]
                for r in range(n):
                    if r!=c: f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
            t=[x+M[i][n]/M[i][i] for i,x in enumerate(t)]
    return t
def factor(K,q,L,inside):
    """rational A near L, on the ray scale fixed by A.B=q; increase the denominator until both are inside"""
    s=max(abs(x) for x in L)
    for d in range(1,400):
        A=[Q(round(x/s*d),d) for x in L]
        if not inside(A): continue
        B=solve(K,A,q)
        if B and inside(B):
            assert prod(K,A,B)==[Q(x) for x in q]
            den=1
            for x in A+B: den=lcm(den,x.denominator)
            assert sum(x*y for x,y in zip(prod(K,A,A),B))>0 and sum(x*y for x,y in zip(prod(K,B,B),A))>0
            return A,B,d
    raise AssertionError(q)
pos=lambda v:all(x>0 for x in v)
KA=tensor(2,{(0,0,0):2,(0,0,1):4}); KB=tensor(2,{(0,0,1):3,(0,1,1):7,(1,1,1):14})
# T_a of (C.40) is half of D^2: D^2=2T
KC=tensor(3,{(0,1,2):1,(1,1,2):2,(0,2,2):2,(1,2,2):4,(2,2,2):8})
def fibre_line_chern_number():
    """Example B. Extract c4 from the symmetric cube with base hyperplane twist."""
    # Set h=1 in the homogeneous degree-four polynomial and interpolate in x.
    # The pairs of twisted roots have products (h+3a)(h+3b)
    # and (h+2a+b)(h+a+2b), where a,b are the Chern roots of the quotient.
    def value(x):
        c1, c2 = 2 + x, x*(2+x)
        return (1+3*c1+9*c2)*((1+c1)**2 + (1+c1)*c1 + c2)
    # Check a quartic at five points before imposing h^3=0 and x^3=-2 h x^2.
    coefficients = [105, 406, 429, 180, 27]
    for x in range(-2, 3):
        assert value(x) == sum(c*x**j for j, c in enumerate(coefficients))
    result = sum(c*(-2)**(j-2) for j, c in enumerate(coefficients) if j >= 2)
    assert result == 177
    return result


def main():
    # C.40 as printed: T1=bc+c^2, T2=ac+2bc+2c^2, T3=ab+b^2+2ac+4bc+4c^2 with D^2=2T
    for t in ((1,2,3),(4,1,5)):
        a,b,c=map(Q,t); T=(b*c+c*c,a*c+2*b*c+2*c*c,a*b+b*b+2*a*c+4*b*c+4*c*c)
        assert prod(KC,[a,b,c],[a,b,c])==[2*x for x in T]
    worst=0; n=0
    for q1 in range(1,31):                                           # flop example, phase I and by symmetry phase II
        for q2 in range(1,4*q1):
            q=(q1,q2) if 2*q1>=q2 else (q1,4*q1-q2)                  # isomorphic phases: X'=X+4Y, Y'=-Y
            if 2*q[0]==q[1]:                                         # attractor on the flop wall: A in the face
                A=[Q(1),Q(0)]; B=solve(KA,A,q); assert B==[Q(q[1],4),0]; n+=1; continue
            L=(sqrt(q[1])/2,(2*q[0]-q[1])/(8*sqrt(q[1]))); worst=max(worst,factor(KA,q,L,pos)[2]); n+=1
    print(f'A: all {n} integral charges with q1<=30 factor as A.B; largest denominator used {worst}')
    worst=0; n=0
    for q1 in range(1,25):
        for q2 in range(2*q1+1,6*q1+12):
            L=newton(KB,(q1,q2),(1,1)); assert pos(L); worst=max(worst,factor(KB,(q1,q2),L,pos)[2]); n+=1
    print(f'B: all {n} charges tested factor as A.B; largest denominator used {worst}')
    worst=0; n=0
    while n<300:
        T1=random.randint(1,12); T2=random.randint(2*T1+1,2*T1+25); T3=random.randint(2*T2+1,2*T2+40); q=(T1,T2,T3)
        L=newton(KC,q,(1,1,1)); assert pos(L); worst=max(worst,factor(KC,q,L,pos)[2]); n+=1
    print(f'C: {n} random charges with h11=3 factor as A.B; largest denominator used {worst}')
    # uniform index from the extremal rays, example B: dual cone {q2>=2q1>=0}
    e1,e2=prod(KB,[Q(1),Q(0)],[Q(1),Q(0)]),prod(KB,[Q(0),Q(1)],[Q(0),Q(1)]); assert e1==[0,3] and e2==[7,14]
    for q1 in range(0,40):
        for q2 in range(2*q1,2*q1+60):
            if (q1,q2)==(0,0): continue
            y=Q(21*q1,7); x=(Q(21*q2)-14*y)/3; assert x.denominator==y.denominator==1 and x>=0 and y>=0
    print('B: 21 q is a sum of the classes D1^2=(0,3) and D2^2=(7,14) for every integral q in the closed dual cone')
    print('B: top Chern number for fibre lines =', fibre_line_chern_number())
    print('all checks passed')
main()
