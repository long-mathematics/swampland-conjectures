#!/usr/bin/env python3
"""Exact character and primitive-twist checks, standard library only."""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import product
from collections import Counter
C=[(3,(1,1,-2),'Z3',1),(4,(1,1,-2),'Z4',1),(6,(1,1,-2),'Z6-I',2),
   (6,(1,2,-3),'Z6-II',1),(7,(1,2,-3),'Z7',1),(8,(1,2,-3),'Z8-I',2),
   (8,(1,3,-4),'Z8-II',2),(12,(1,4,-5),'Z12-I',2),(12,(1,5,-6),'Z12-II',3)]
B=[(2,2,(1,0,-1),'Z2xZ2',1),(2,4,(1,0,-1),'Z2xZ4',2),
   (2,6,(1,0,-1),'Z2xZ6-I',3),(2,6,(1,1,-2),'Z2xZ6-II',2),
   (3,3,(1,0,-1),'Z3xZ3',2),(3,6,(1,0,-1),'Z3xZ6',3),
   (4,4,(1,0,-1),'Z4xZ4',2),(6,6,(1,0,-1),'Z6xZ6',4)]
def data():
    return [((n,),[v],name,D) for n,v,name,D in C]+[((n,m),[(0,1,-1),v],name,D) for n,m,v,name,D in B]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def main():
    assert __debug__
    for mod,tw,name,D in data():
        zero=(0,)*len(mod); full=set(product(*(range(m) for m in mod)))
        S={zero}|{tuple(e*x%m for x,m in zip(v,mod)) for v in zip(*tw) for e in (-1,1)}
        reached={zero}; counts=[1]
        while reached!=full:
            nxt={tuple((x+y)%m for x,y,m in zip(a,b,mod)) for a in reached for b in S}
            assert nxt!=reached
            reached=nxt;counts.append(len(reached))
        assert len(counts)-1==D
        if name=='Z6xZ6':
            assert counts==[1,7,19,34,36]
            T={zero}
            for _ in range(3):T={tuple((x+y)%m for x,y,m in zip(a,b,mod)) for a in T for b in S}
            assert full-T=={(2,4),(4,2)}
        print(name,counts)
    for n,v,name,D in C:
        for k in range(1,n):
            if gcd(k,n)!=1:continue
            x=[F(k*a,n) for a in v];f=[y%1 for y in x]
            assert min(f)>0 and min(min(y,1-y) for y in f)==F(1,n)
            d=sum(y*(1-y)/2 for y in f); age=sum(f);assert age in (1,2)
            r=[-int(y//1)-(age==2) for y in x]
            assert sum(r)%2==1 and sum((y+z)**2 for y,z in zip(x,r))/2+d==F(1,2)
            # local level matching means h = x^2/2 + j/n, and h-1+d has integral n multiple
            assert (n*(sum(y*y for y in x)/2-1+d)).denominator==1
            assert 0<1-d<1
        print(name,'all primitive sectors: nonzero twist, gap 1/N, NS ground and matching')
    a=(1,-1,0,0,0,0,0,0); b=(3,1,1,1,0,0,0,0); c=(1,0,0,0,3,1,1,0)
    assert all(sum(x)%2==0 for x in [a,b,c])
    A=a+b; B=tuple(-x for x in a)+c; p=a+(0,)*8
    assert (dot(A,A),dot(B,B),dot(A,B))==(14,14,1)
    assert (dot(p,A)%6,dot(p,B)%6)==(2,4)
    for k,j in product(range(6),repeat=2):
        o=lcm(6//gcd(k,6),6//gcd(j,6)); z=F(o*(k*k+j*j),3)
        assert z.denominator==1 and z.numerator%2==0
    # Hexagonal formula at rational t, B, modular row, two equivalent norm formulas.
    for t,b,c,d in product([F(1,4),F(1),F(5,2)], [F(-2,3),F(0),F(3,5)],range(-3,4),range(-3,4)):
        if gcd(c,d)!=1:continue
        # G=[[t,t/2],[t/2,t]], n=(d,0), w=(0,c), B12=b.
        norm=(F(4,3)/t*(d-b*c)**2+t*c*c)/2
        formula=F(2,3)/t*((d-b*c)**2+F(3,4)*t*t*c*c)
        assert norm==formula
    # RR witness: lattice root, independent shifts, covector fraction and rotation.
    V=(1,-1,0,0,0,0,0,0); W=(0,0,1,1,2,0,0,0); P=(0,0,1,0,0,1,0,0)
    assert (dot(P,P),dot(P,W),dot(P,V),dot(W,W))==(2,1,0,6)
    assert all(any((i*x+j*y)%3 for x,y in zip(V,W)) for i,j in product(range(3),repeat=2) if i or j)
    # a,b in -1 mod3: a^2+ab+b^2 positive multiple of 3; bound attained at (-1,-1).
    assert min(a*a+a*b+b*b for a,b in product(range(-7,8),repeat=2) if a%3==b%3==2)==3
    for a,b in product(range(-3,4),repeat=2):
        k=(F(a)-F(1,3),F(b)-F(1,3))
        assert all((u+F(1,3)).denominator==1 for u in (-k[0]-k[1],k[0]))
    print('ALL W17 PAPER CHECKS PASSED')
if __name__=='__main__':main()
