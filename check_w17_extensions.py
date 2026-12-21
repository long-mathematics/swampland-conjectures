#!/usr/bin/env python3
"""Exact finite checks for W17-ABELIAN.md and W17-MAGNETIC.md.
No physics existence theorem is tested. Standard library only.
"""
from fractions import Fraction as F
from itertools import product
from collections import deque
from math import gcd, lcm, isqrt
from check_w17 import hnf, gram_det
from check_w24 import S as SHIFTS, e8roots2, dot, lattice2

def phases():
    cyclic = [
        (3,(1,1,-2),"Z3",1),(4,(1,1,-2),"Z4",1),
        (6,(1,1,-2),"Z6-I",2),(6,(1,2,-3),"Z6-II",1),
        (7,(1,2,-3),"Z7",1),(8,(1,2,-3),"Z8-I",2),
        (8,(1,3,-4),"Z8-II",2),(12,(1,4,-5),"Z12-I",2),
        (12,(1,5,-6),"Z12-II",3)]
    dual = [
        (2,2,(1,0,-1),"Z2xZ2",1),(2,4,(1,0,-1),"Z2xZ4",2),
        (2,6,(1,0,-1),"Z2xZ6-I",3),(2,6,(1,1,-2),"Z2xZ6-II",2),
        (3,3,(1,0,-1),"Z3xZ3",2),(3,6,(1,0,-1),"Z3xZ6",3),
        (4,4,(1,0,-1),"Z4xZ4",2),(6,6,(1,0,-1),"Z6xZ6",4)]
    rows = [((n,),[v],name,d) for n,v,name,d in cyclic] + [
        ((n,m),[(0,1,-1),v],name,d) for n,m,v,name,d in dual]
    for mods, vs, name, expected in rows:
        zero = (0,)*len(mods)
        S = {zero} | {tuple(sign*x % m for x,m in zip(c,mods))
                      for c in zip(*vs) for sign in (-1,1)}
        def add(a,b): return tuple((x+y)%m for x,y,m in zip(a,b,mods))
        distances = {zero:0}
        q = deque([zero])
        while q:
            a=q.popleft()
            for b in S:
                x=add(a,b)
                if x not in distances:
                    distances[x]=distances[a]+1
                    q.append(x)
        full=set(product(*(range(m) for m in mods)))
        assert distances.keys()==full
        assert max(distances.values())==expected
        if name=="Z6xZ6":
            assert [sum(d<=k for d in distances.values()) for k in range(1,5)]==[7,19,34,36]
            assert {x for x,d in distances.items() if d==4}=={(2,4),(4,2)}
        print(name, "diameter", expected)

def exceptional():
    a=(1,-1,0,0,0,0,0,0); b=(3,1,1,1,0,0,0,0); c=(1,0,0,0,3,1,1,0)
    A=a+b; B=tuple(-x for x in a)+c
    assert all(lattice2(tuple(2*x for x in g)) for g in (a,b,c))
    assert (dot(A,A),dot(B,B),dot(A,B))==(14,14,1)
    P=a+(0,)*8
    assert dot(P,P)==2 and (dot(P,A)%6,dot(P,B)%6)==(2,4)
    for k,j in product(range(6),repeat=2):
        o=lcm(6//gcd(k,6),6//gcd(j,6))
        x=F(o*(k*k+j*j),3)
        assert x.denominator==1 and x.numerator%2==0
    print("Z6xZ6: 36 elementwise level matching congruences checked")

def twisted():
    for p,a,expected in [(3,(1,1,-2),F(1,3)),(7,(1,2,-3),F(2,7))]:
        for k in range(1,p):
            v=tuple(F(k*x,p) for x in a)
            frac=tuple(x%1 for x in v)
            delta=sum(x*(1-x)/2 for x in frac)
            assert delta==expected
            assert min(min(x,1-x) for x in frac)==F(1,p)
            # Spacetime weight zero, three integer internal entries with odd sum.
            assert any(sum(F(r+x)**2 for r,x in zip(rs,v))/2+delta==F(1,2)
                       for rs in product(range(-4,5),repeat=3) if sum(rs)%2==1)
        print("Z"+str(p)+": all twisted vacuum corrections and NS weights checked")

def obstruction():
    W=(0,0,1,1,2,0,0,0); V=(1,-1,0,0,0,0,0,0)
    P=(0,0,1,0,0,1,0,0)
    assert (dot(W,W),dot(P,P),dot(P,W),dot(P,V),dot(W,V))==(6,2,1,0,0)
    for a,b in product(range(3),repeat=2):
        if a or b:
            assert any((a*x+b*y)%3 for x,y in zip(V,W))
    # k=(a/3,b/3), a,b=-1 (mod 3): a^2+ab+b^2 is positive and a multiple of 3.
    assert (1+1+1)%3==0
    minval=min(F(4,27)*(a*a+a*b+b*b) for a,b in product(range(-10,11),repeat=2) if a%3==b%3==2)
    assert minval==F(4,9)
    print("small-radius witness: min k^T G0^-1 k = 4/9")

def sumlat(*bases): return hnf([list(x) for B in bases for x in B])
def inverse(A):
    n=len(A); M=[list(map(F,r))+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c])
        M[p],M[c]=M[c],M[p]
        z=M[c][c]; M[c]=[x/z for x in M[c]]
        for i in range(n):
            if i!=c:
                z=M[i][c]; M[i]=[x-z*y for x,y in zip(M[i],M[c])]
    return [r[n:] for r in M]
def dual(B):
    # Row basis in 6P coordinates, physical pairing /36.
    I=inverse(B)
    D=[[36*I[j][i] for j in range(16)] for i in range(16)]
    assert all(x.denominator==1 for r in D for x in r)
    return hnf([[int(x) for x in r] for r in D])
def idx(A,B):
    # [B:A]; prove inclusion and compute exact index.
    assert gram_det(sumlat(A,B))==gram_det(B)
    q=gram_det(A)/gram_det(B)
    assert q.denominator==1 and isqrt(q.numerator)**2==q.numerator
    return isqrt(q.numerator)
def same(A,B): return idx(A,B)==idx(B,A)==1

def w24():
    roots=sorted({r+(0,)*8 for r in e8roots2()}|{(0,)*8+r for r in e8roots2()})
    Lam=hnf([[3*a for a in r] for r in roots])
    V,W1,W2=[[2*a for a in x] for x in SHIFTS]
    assert gram_det(Lam)==1
    M=sumlat(Lam,[W1,W2]); L=dual(M)
    E=sumlat(L,[V]); Gam=sumlat(M,[V])
    Lam1=sumlat(L,[W1,W2])
    assert gram_det(Lam1)==1 and all(dot(x,x)%72==0 for x in Lam1)
    assert all(dot(x,y)%36==0 for x,y in product(Lam1,repeat=2))
    assert same(sumlat(Lam,Lam1),M)
    assert idx(L,Lam)==idx(L,Lam1)==9
    assert idx(L,Gam)==243 and idx(L,E)==3 and idx(E,Gam)==81
    G0=sumlat(Lam,[V]); G1=sumlat(Lam1,[V])
    Gs=dual(Gam); Ds=dual(E); D0=dual(G0); D1=dual(G1)
    assert same(sumlat(G0,G1),Gam)
    assert same(sumlat(D0,D1),Ds)
    assert idx(Gs,M)==243 and idx(Gs,Ds)==81
    assert idx(Gs,D0)==idx(Gs,D1)==9
    for B in (M,Ds):
        assert idx(sumlat(Gs,[[3*x for x in r] for r in B]),Gs)==1
    assert idx(sumlat(L,[[3*x for x in r] for r in M]),L)==1
    print("W24: complementary even unimodular lattice; indices 243, 81, 9, 9 verified")

if __name__=="__main__":
    phases(); exceptional(); twisted(); obstruction(); w24()
    print("ALL W17 EXTENSION CHECKS PASSED")
