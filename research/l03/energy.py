"""Exact support calculations for the classical rank theorem.

No packages outside the standard library. The data generated here are
the tree families from the classification in README.md.
"""
from fractions import Fraction as Q
from functools import cache
from math import gcd
from typing import NamedTuple

if not __debug__:
    raise RuntimeError("enable assertions")


class Tree(NamedTuple):
    square: list
    weight: list
    adj: list
    rho: list

    @property
    def n(self):
        return len(self.square)-1


def make(b,m,edges=None):
    n=len(b)
    if edges is None:
        edges=[(i,i+1) for i in range(n-1)]
    assert len(m)==n and len(edges)==n-1
    adj=[[] for _ in b]
    for i,j in edges:
        assert i!=j and j not in adj[i]
        adj[i].append(j)
        adj[j].append(i)
    assert gcd(*m)==1 and min(m)>0
    assert all(m[i]*b[i]==sum(m[j] for j in adj[i]) for i in range(n))
    assert sum((2-v)*x for v,x in zip(b,m))==2
    # A 1 touching a 4 has at most half its defining dimension in rank.
    rho=[Q(1,2) if v==1 and any(b[j]==4 for j in adj[i]) else Q(1)
         for i,v in enumerate(b)]
    assert 2*b.count(4)<=n-1
    return Tree(b,m,adj,rho)


@cache
def graph(name):
    family=name[0]
    t=int(name[1:])
    if family=="D":
        assert t>=4 and t%2==0
        b=[4]+[1,4]*((t-4)//2)
        m=[1 if v==4 else 2 for v in b]
        k=len(b)
        edges=[(i,i+1) for i in range(k-1)]
        edges+=[(0,k),(0,k+1),(k-1,k+2),(k-1,k+3)]
        return make(b+[1]*4,m+[1]*4,edges)
    if family=="E":
        # The three arm lengths are the denominators minus one.
        den={7:[2,4,4],8:[2,3,6]}[t]
        b,m,edges=[4],[max(den)//2],[]
        for d in den:
            prev=0
            for j in range(1,d):
                edges.append((prev,len(m)))
                prev=len(m)
                b.append(1 if j%2 else 4)
                m.append((max(den)*(d-j)//d)//(1 if j%2 else 2))
        return make(b,m,edges)
    if family=="C":
        return make([1]+[2]*t+[1],[1]*(t+2))
    if family=="L":
        return make([2,1]+[4,1]*t+[2],[1,2]+[1,2]*t+[1])
    if family=="F":
        return {1:make([2,2,2,1,4],[1,2,3,4,1]),
                2:make([2,2,1,4,1],[1,2,3,1,1])}[t]
    if family=="A":
        b,m=[2,2]+[2]*t+[1,2],[1,2]+[2]*t+[2,1]
    else:
        assert family=="B"
        b,m=[1,4]+[1,4]*t+[1,2,1],[1,1]+[2,1]*t+[2,1,1]
    return make(b,m,[(i,i+1) for i in range(len(b)-2)]+[(1,len(b)-1)])


def names(limit=49):
    for prefix,start,step in [("D",4,2)]+[(c,0,1) for c in "CLAB"]:
        for i in range(start,limit+1,step):
            name=prefix+str(i)
            if graph(name).n<=limit:
                yield name
    for name in ("E7","E8","F1","F2"):
        if graph(name).n<=limit:
            yield name


@cache
def cuts(name,root=0):
    b,m,adj,rho=graph(name)
    beta=15/sum(t*v for t,v in zip(m,rho))
    edges=[]
    def visit(i,parent):
        u=m[i]*(2-b[i])
        w=m[i]*rho[i]
        for j in adj[i]:
            if j==parent:
                continue
            a,z=visit(j,i)
            u+=a
            w+=z
        if parent>=0:
            # Sum of r*, linear offset in the energy, twice conductance.
            edges.append((Q(u,2)+beta*w,Q(15*u,2)-beta*w,2*m[i]*m[parent]))
        return u,w
    total,scale=visit(root,-1)
    assert total==2 and beta*scale==15 and len(edges)==len(b)-1
    c=29*len(edges)-sum(z*z/d for _,z,d in edges)
    return beta,c,edges


def penalty(name,J):
    if not J:
        return Q(0)
    b,m,adj,rho=graph(name)
    values=[]
    for i in range(len(b)):
        if b[i]!=1 or m[i]!=1:
            continue
        _,_,edges=cuts(name,i)
        values.append(sum(max(Q(0),u+Q(J,2)-16)**2/d for u,_,d in edges))
    return min(values) if values else None


def threshold(name,J):
    beta,c,_=cuts(name)
    p=penalty(name,J)
    if p is None:
        return None
    n=graph(name).n
    # Use both the pure rank and rank-plus-tensor objectives.
    return beta*min(464,472-n)+c+p-244


def horizontal(J):
    """Maximum vector dimension. J=0 permits SO sizes through 23."""
    def dim(n):
        return n*(n-1)//2
    # Unit costs are twice x. A positive SU also dominates Sp at the same x.
    options=[(2*q,q*q-1) for q in range(2,17)]
    if not J:
        options+=[(q,dim(q)) for q in range(8,24)]
    elif J==24:
        options.append((8,dim(8)))
    value=[0]*(33-J)
    for i in range(1,len(value)):
        value[i]=max([value[i-1]]+[value[i-cost]+y for cost,y in options if cost<=i])
    return dim(J)+value[-1]


def verify():
    all_names=list(names())
    print(len(all_names),"possible supports through n=49")
    assert all(Q(0)<cuts(x)[0]<29 for x in all_names)
    assert min(cuts(x)[1]-graph(x).n*cuts(x)[0] for x in all_names)==Q(43,2)
    for J in [0]+list(range(24,33)):
        values=sorted((v,x) for x in all_names if (v:=threshold(x,J)) is not None)
        V=horizontal(J)
        print(J or "small", "external V <=",V,"minimum",*values[0])
        if J!=32:
            assert values[0][0]>V
        else:
            assert V==496 and values[0]==(484,"E8") and values[1][0]>V
            assert cuts("E8")[0]==1 and 29-1>12 and Q(43,2)>12
    print("Only one E8-shaped support with SO(32) remains at either threshold.")


if __name__=="__main__":
    verify()
