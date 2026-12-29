"""Check two local anomaly examples and the count correction in matter.md."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement


def dot(v,w):
    assert len(v)==len(w)
    return sum(a*b for a,b in zip(v,w))


def vec(n, i):
    return tuple(int(j==i) for j in range(n))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def head(kind,n):
    # (dimension, lambda, adjoint A B C, extra hyper dimension, extra A B C)
    if kind=="SO":
        return n*(n-1)//2, 2, (n-2,n-8,3), 0, (0,0,0)
    return n*n-1, 1, (2*n,2*n,6), n*(n+1)//2, (n+2,n+8,3)


def check(kind,diffs):
    r = len(diffs)
    n = [sum(diffs[i:]) for i in range(r)] + [0]
    assert n[0]>=8 and n[-2]>=8
    dim,lam,adj,extra,trace = head(kind,n[0])
    H, V = extra, dim
    # Fundamentals still required at node zero include the bifundamental.
    left = n[0]-8
    assert left>=n[1] and trace[1]+left==adj[1]
    b = 4 if kind=="SO" else 1
    assert lam*(trace[0]+left-adj[0]) == -6*lam
    assert lam*lam*(trace[2]-adj[2]) == -3*b
    H += n[0]*(left-n[1])
    for i in range(1,r):
        free=2*n[i]-n[i-1]-n[i+1]
        assert free>=0
        V += n[i]*n[i]-1
        H += n[i]*(free+n[i-1])  # each bifundamental just once
    Delta = H-V
    assert 2*Delta==sum(d*(d-15) for d in diffs)+2*(r-(kind=="SO"))
    assert Delta>=-27*r-(kind=="SO")
    if min(diffs)==max(diffs)==8:
        assert Delta==-27*r-(kind=="SO")
    if r==2 and diffs==(8,8):
        original = -28 if kind=="SO" else -27
        assert Delta==original-27
        print(kind,n[:-1],"Hch",H,"V",V,"Delta",Delta,"printed row",original)


for kind in ("SU","SO"):
    for length in range(1,9):
        for d in combinations_with_replacement(range(8,14),length):
            check(kind,d)
    for length in range(2,137):
        if length>2:
            check(kind,(8,)*length)
        assert 273-29*length+27*length+(kind=="SO")>=0
    for r in range(2,10):
        rows=[tuple((1+(kind=="SO"))*x for x in vec(r,0))]
        rows += [sub(vec(r,i),vec(r,i-1)) for i in range(1,r)]
        for i,row in enumerate(rows):
            assert sum(row)==((1+(kind=="SO")) if i==0 else 0)
            assert dot(row,row)==((1+(kind=="SO"))**2 if i==0 else 2)
            for j in range(i):
                assert dot(row,rows[j])==(-1-(kind=="SO" and j==0) if j==i-1 else 0)

# A nonaligned SO example and the alternative orientation of its first root.
def reflect(x):
    return tuple(Q(sum(x),2)-v for v in x)
u=(-1,1,1,1)
v=(1,-1,0,0)
assert reflect(u)==(2,0,0,0) and reflect(v)==(-1,1,0,0)
assert dot(u,u)==4 and dot(v,v)==2 and dot(u,v)==-2
for i in range(2,4):
    assert reflect(sub(vec(4,1),vec(4,i)))==sub(vec(4,i),vec(4,1))
for x in product(range(-2,3),repeat=4):
    w=reflect(x)
    assert dot(w,w)==dot(x,x) and sum(w)==sum(x) and reflect(w)==x
    if dot(x,u)==dot(x,v)==0:
        assert all(z.denominator==1 for z in w) and w[:2]==(0,0)
print("Trace, chain, lattice, and coordinate checks passed.")
