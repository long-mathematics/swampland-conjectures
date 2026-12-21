"""Exact L04 certificates; no external dependencies."""
from fractions import Fraction as F
from math import gcd
from functools import reduce

B = [
    [2,1,1,1,1,1,1,1,1,0,0],
    [-1,1,1,0,0,0,0,0,0,1,1],
    [0,-1,0,1,0,0,0,0,0,1,0],
    [0,0,0,-1,1,0,0,0,0,0,0],
    [0,0,-1,0,0,1,0,0,0,0,1],
    [0,0,0,0,0,-1,1,0,0,0,0],
]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def norm(x): return dot(x,x)
def levels(x): return tuple(-dot(b,x) for b in B)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def basis(n,i): return tuple(int(j==i-1) for j in range(n))
u=(-2,-1,-1,-1,-1,-1,-1,5,5,0,0)
v=(-1,0,-1,0,0,-1,-1,2,3,0,0)
z=(0,0,0,0,0,0,0,1,-1,0,0)
zero=(0,)*6
dim=(248,52,14,3,14,3)
cox=(30,9,4,2,4,2)
def cost(k): return sum(F(a*d,a+h) for a,d,h in zip(k,dim,cox))
def probe(m,blocks,expected):
    assert sum(map(sum,blocks))==3*m-2
    assert sum(map(norm,blocks))==m*m
    assert reduce(gcd,[m]+[x for b in blocks for x in b])==1
    k=[levels(x) for x in blocks]
    assert min(a for x in k for a in x)>=0
    assert sum(map(cost,k))==expected

def check():
    assert [[dot(a,b) for b in B] for a in B]==[
        [12,0,0,0,0,0],[0,5,0,0,0,0],[0,0,3,-1,0,0],
        [0,0,-1,2,0,0],[0,0,0,0,3,-1],[0,0,0,0,-1,2]]
    assert [sum(b) for b in B]==[10,3,1,0,1,0]
    assert sum(dim)==334 and 16-334+29*11==1
    assert 273*11==3003
    for x,s,n in [(u,2,60),(v,1,17),(z,0,2),(add(u,z),2,62)]:
        assert levels(x)==zero and sum(x)==s and norm(x)==n
    coeff=[F(5,6),F(3,5),F(2,5),F(1,5),F(2,5),F(1,5)]
    assert all(1-F(u[j],30)==sum(c*b[j] for c,b in zip(coeff,B)) for j in range(11))
    assert norm(tuple(F(a)-F(b,2) for a,b in zip(v,u)))==2
    assert dot(u,tuple(F(a)-F(b,2) for a,b in zip(v,u)))==0
    for s in range(-100,101):
        M=15*s*s+2*(s%2)
        assert M>=17*abs(s) and M>=43*s-26
    assert max(m*m-51*m+34 for m in range(1,51))<0
    assert max(m*m-129*m+3544 for m in range(51,90))<0
    assert 15*(3-F(2,90))**2>133
    probe(89,[u]*126+[add(u,z)]*5+[v]*3,F(0))
    ws=[
        (0,0,0,0,0,0,0,-1,0,0,0),
        (1,0,0,0,0,0,0,-1,-1,0,0),
        (-1,0,0,0,0,0,0,1,1,-1,0),
        (0,0,0,0,-1,0,0,1,0,0,0),
        (-1,0,0,0,0,0,0,1,1,0,-1),
        (0,0,0,0,0,0,-1,1,0,0,0),
    ]
    for j,w in enumerate(ws):
        assert levels(w)==basis(6,j+1)
        k=-sum(w)
        r,rem=divmod(8100-8040-17*k-norm(w),2)
        assert rem==0 and 0<=r<=134 and k in (0,1)
        probe(90,[add(u,z)]*r+[u]*(134-r)+[v]*k+[w],cost(basis(6,j+1)))
        assert cost(basis(6,j+1))<=20
    probe(90,[u]*127+[add(u,z)]*5+[v]+[add(u,ws[0])]*3,F(24))
    assert 135*11==1485
    print("L04: exact Gram, sharp neutral threshold 134, six coverage probes, and 24 > 20 obstruction verified.")

if __name__=="__main__": check()
