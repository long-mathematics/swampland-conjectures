"""Exact local checks for branching.md. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("enable assertions")


def dot(x, y):
    return sum(t*y.get(i, 0) for i, t in x.items())


def add(*rows):
    out = Counter()
    for row in rows:
        out.update(row)
    return {i: t for i, t in out.items() if t}


def matter(k, n, nbr):
    # nbr[i] consists of the SO indices joined to Sp(k[i]).
    w = [0]*len(n)
    f2 = []
    shared = 0
    for a, js in zip(k, nbr, strict=True):
        f2.append(4*a+16-sum(n[j] for j in js))
        for j in js:
            w[j] += a
            shared += a*n[j]
    res = [b-8-u for b, u in zip(n, w)]
    assert min(f2+res) >= 0
    H = shared + sum(a*f for a, f in zip(k, f2)) + sum(b*r for b, r in zip(n, res))
    V = sum(a*(2*a+1) for a in k) + sum(b*(b-1)//2 for b in n)
    x = sum(a*(2-len(js)) for a, js in zip(k, nbr))
    D = 2*(H-V+28*len(n))
    assert D == (sum(r*(r+1) for r in res)+4*sum(a*a for a in k)
                 -sum(u*u for u in w)+15*x)
    assert D == sum((b-7)*r for b, r in zip(n, res))+sum(a*f for a,f in zip(k,f2))+7*x
    return H, V, f2, res


def reduce_center(k, n, nbr):
    # First Sp is trivalent. Compare two independent totals of physical
    # dimensions and the new fundamental slots after adjoining the SO.
    H,V,f2,res = matter(k,n,nbr)
    a, js = k[0], set(nbr[0])
    assert len(js)==3 and a>=8
    m = [b-a if j in js else b for j,b in enumerate(n)] + [a]
    new = []
    for row in nbr[1:]:
        assert len(js.intersection(row))<=1
        new.append(row+([len(n)] if js.intersection(row) else []))
    h,v,f,r = matter(k[1:],m,new)
    assert h-v==H-V and f==f2[1:]
    assert r==res+[f2[0]+sum(res[j] for j in js)]
    return k[1:],m,new


def cycle(r):
    T = 2*r+2
    def row(i, sign):
        j = (i+1) % (r+1)
        return {2*i: 1, 2*i+1: 1, 2*j: sign, 2*j+1: -sign}
    A = [row(i, 1) for i in range(r+1)]
    B = [row(i, -1) for i in range(r+1)]
    assert all(dot(u, v)==0 for u, v in combinations(A+B, 2))
    so = [A[0],B[0]] + A[:0:-1]
    pos = [0] + list(range(2*r, 2, -2))
    k = [8*i for i in range(r, 0, -1)]
    nbr = [[j for j, u in enumerate(so) if u.get(x)] for x in pos]
    assert nbr[0] == [0, 1, 2] and all(js == [i+1,i+2] for i, js in enumerate(nbr[1:], 1))
    n = [8+sum(a for a, js in zip(k,nbr) if j in js) for j in range(len(so))]
    H, V, f2, res = matter(k, n, nbr)
    assert H-V==-28*T and not any(f2+res)
    assert 273-29*T+V-H==273-T>=0
    # Appending the new column and retiring the current Sp site.
    tmp = (k,n,nbr)
    for i, x in enumerate(pos):
        links = [u for u in so if u.get(x)]
        assert len(links)==3 and all(u[x]==1 for u in links)
        aux = add({x: -4}, *links)
        assert aux == B[r-i] and all(dot(aux,u)==0 for u in so)
        assert all(aux.get(y,0) in (0,1) for y in pos[i+1:])
        assert k[i]-sum(a*aux.get(y,0) for a,y in zip(k[i+1:],pos[i+1:]))==8
        so.append(aux)
        tmp = reduce_center(*tmp)
    assert tmp == ([],[8]*T,[])
    assert len(so)==T
    assert all(sum(u.values())==2 and dot(u,u)==4 for u in so)
    if r==1:
        assert (H,V)==(384,496)
        print("Three SO(16) and one Sp(8):", H, V, H-V, "head-only", -28*3)


for length in range(1,136):
    cycle(length)

# Direct count with nonzero remainders, including half-integral F.
for rank in range(8, 14):
    for leaves in product(range(4), repeat=3):
        if sum(leaves)>rank-8:
            continue
        for spare in product(range(3), repeat=3):
            if sum(leaves)+sum(spare)>rank-8:
                continue
            k = [rank] + [1]*sum(leaves)
            nbr = [[0,1,2]] + [[j] for j in range(3) for _ in range(leaves[j])]
            n = [8+rank+d+s for d,s in zip(leaves,spare)]
            if any(b>20 and d for b,d in zip(n,leaves)):
                continue
            H, V, _, _ = matter(k,n,nbr)
            assert H-V>=-112
            reduce_center(k,n,nbr)

# Odd unimodular basis L,H,e_1,...,e_12, L^2 = +1.
def pair(u,v):
    return 2*u.get(0,0)*v.get(0,0)-dot(u,v)

L, p = {0:1}, {1:1}
f = {0:1,1:-1}
b0 = {0:3, **{i:-1 for i in range(1,14)}}
s = [add(f,{i:-1 for i in range(j,j+4)}) for j in (2,6,10)]
leaves = [{i:1} for i in range(2,14)]
J = {0:20, 1:-10, **{i:-1 for i in range(2,14)}}
assert pair(b0,b0)==-4 and b0==add(p,p,*s)
assert pair(f,f)==0 and pair(b0,f)==2 and pair(p,f)==1
assert pair(J,J)>0 and pair(J,f)>0
for u in [p]+s+leaves:
    assert pair(J,u)>0 and pair(b0,u)==2+pair(u,u)
for u,v in combinations([p]+s+leaves,2):
    assert pair(u,v) in (0,1)
for j,u in enumerate(s):
    assert pair(u,u)==-4 and pair(p,u)==1
    assert add(u,*leaves[4*j:4*j+4])==f
    assert pair(f,u)==0
assert all(sum(pair(v,u) for u in [p]+s)==1 for v in leaves)
assert 273-29*13+112==8


def sp(k, level=1):
    return Q(level*k*(2*k+1),level+k+1)


def orth(n, level=1):
    return Q(level*n*(n-1),2*(level+n-2))


for a, b, c, d in product(range(3),repeat=4):
    if 2*a+b+c+d in (1,2):
        assert sp(8,a)+sum(orth(16,i) for i in (b,c,d)) <= (8 if 2*a+b+c+d==1 else 20)
assert sp(8)==Q(68,5) and sp(12)>20 and sp(8,2)>20
assert orth(16)==8 and orth(16,2)==15 and orth(22,2)>20
assert orth(16)+sp(8)>20 and 2*orth(16)+sp(8)>20
print("Sharp chain counts 1..135, surplus slots and the T=13 probe checks passed.")
