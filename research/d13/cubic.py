"""Exact arithmetic for the positive cubic and the flat example in rays.md."""
from fractions import Fraction as Q
from itertools import permutations, product
from collections import Counter


def poly_mul(*args):
    d={(0,0,0): 1}
    for other in args:
        h=Counter()
        for a,r in d.items():
            for b,s in other.items():
                h[tuple(i+j for i,j in zip(a,b))] += r*s
        d=h
    return d


def partial(p,i):
    return {tuple(t-int(k==i) for k,t in enumerate(a)): a[i]*c
            for a,c in p.items() if a[i]}


def minor(H,r):
    out=Counter()
    for p in permutations(range(r)):
        sign=(-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        for a,c in poly_mul(*(H[i][p[i]] for i in range(r))).items():
            out[a]+=sign*c
    return out


def dot(u,v):
    assert len(u)==len(v)
    return sum(a*b for a,b in zip(u,v))


def tr(A):
    return tuple(zip(*A))


def mul(A,B):
    return tuple(tuple(dot(a,b) for b in tr(B)) for a in A)


def diag(x):
    return tuple(tuple(a*int(i==j) for j in range(len(x))) for i,a in enumerate(x))


def scale(A,r):
    return tuple(tuple(r*i for i in v) for v in A)


def check():
    E=range(3)
    powers=[p for p in product(range(4),repeat=3) if sum(p)==3]
    P=dict(zip(powers,(1,29,147,62,16,320,147,16,29,1),strict=True))
    assert all(P[a]==P[a[::-1]] for a in powers)
    assert sum(P.values())==768
    H=[[partial(partial(P,i),j) for j in E] for i in E]
    for r in (1,2,3):
        terms=minor(H,r)
        assert len(terms)==(r+1)*(r+2)//2
        assert all((-1)**(r+1)*v>0 for v in terms.values())
    d=tuple(Q(sum(partial(P,i).values()),768) for i in E)
    assert d==(Q(3,4),Q(3,2),Q(3,4))
    G=tuple(tuple((d[i]*d[j]-Q(sum(H[i][j].values()),768))/2 for j in E)
            for i in E)
    assert scale(G,32)==((7,4,1),(4,16,4),(1,4,7))
    # Rows of Y are the components of the tower marks.
    Y=((0,Q(2,3),Q(4,3)),(Q(5,3),-Q(1,6),1),(1,Q(3,2),-1))
    gram=mul(mul(Y,G),tr(Y))
    assert scale(gram,6)==((5,3,3),(3,5,3),(3,3,9))
    powers=scale(mul(G,tr(Y)),2)
    assert scale(powers,4)==((1,3,3),(4,2,6),(3,2,0))
    A=mul(mul(diag([1/x for x in d]),powers),diag([3,3,1]))
    assert A==((1,3,1),(2,1,1),(3,2,0))
    assert mul(([Q(3,2),Q(3,4),Q(3,4)],),Y)==((2,2,2),)
    assert tuple(map(sum,tr(powers)))==(2,Q(7,4),Q(9,4))
    print("Positive cubic",d,"rates",tuple(map(sum,tr(powers))))

    # L = L0 + sqrt(6) L1. Verify L^t L = 2G.
    L0=scale(((1,2,1),)*3,Q(1,4))
    L1=scale(((2,-1,-1),(-1,2,-1),(-1,-1,2)),Q(1,12))
    assert all(sum(r)==0 for r in L1)
    assert mul(tr(L0),L1)==((0,0,0),)*3
    for i in E:
        for j in E:
            assert mul(tr(L0),L0)[i][j]+6*mul(tr(L1),L1)[i][j]==2*G[i][j]
    print("Flat cubic has the same metric and degrees at the diagonal")


if __name__=="__main__":
    check()
