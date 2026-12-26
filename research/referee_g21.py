"""Additional G21 checks, independent of the two proposed checkers. Python >= 3.9."""
from itertools import combinations, product
from math import gcd, isqrt
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
F = range(3)
V = list(product(F, repeat=3))
zero = V[0]
def sub(v,w):
    return tuple((a-b)%3 for a,b in zip(v,w))
def add(v,w):
    return tuple((a+b)%3 for a,b in zip(v,w))
def neg(v):
    return sub(zero,v)

# Integral coordinates a+b*pi, pi=zeta-1. The first three entries are a.
def cycle(v):
    return (v[2],v[0],v[1],v[5],v[3],v[4])
def zeta(v, powers=(1,1,1)):
    a,b = list(v[:3]),list(v[3:])
    for i,j in enumerate(powers):
        for _ in range(j):
            a[i],b[i]=a[i]-3*b[i],a[i]-2*b[i]
    return tuple(a+b)
def pi(v):
    return tuple(a-b for a,b in zip(zeta(v),v))
def diag(v):
    return zeta(v,(0,1,2))
def Q(v):
    return zeta(v,(1,0,0))
def conjugate(v):
    return tuple(x-3*y for x,y in zip(v[:3],v[3:]))+tuple(-x for x in v[3:])
def actual_conjugation(v):
    return tuple(-x for x in zeta(conjugate(v)))

# Exhaust all normalized lattices mod 3 via RREF over F3^6, without positing U or W.
def subspaces():
    for k in range(7):
        for pivots in combinations(range(6),k):
            positions=[(i,j) for i,d in enumerate(pivots) for j in range(d+1,6) if j not in pivots]
            rows=[[int(j==d) for j in range(6)] for d in pivots]
            for entries in product(F,repeat=len(positions)):
                for (i,j),entry in zip(positions,entries):
                    rows[i][j]=entry
                yield pivots,rows

def stable(pivots,rows,g):
    for r in rows:
        t=g(r)
        if any((v-sum(t[d]*rr[j] for d,rr in zip(pivots,rows)))%3 for j,v in enumerate(t)):
            return False
    return True
def span_mod_3(rows):
    return frozenset(tuple(sum(a*b for a,b in zip(coeff,c))%3 for c in zip(*rows))
                     for coeff in product(F,repeat=len(rows)))

count=0
stable_spaces=set()
for pivots,rows in subspaces():
    count+=1
    if not all(any(r[j] for r in rows) for j in F):
        continue
    if all(stable(pivots,rows,g) for g in (pi,cycle,diag)):
        stable_spaces.add(span_mod_3(rows))
print("Subspaces examined:",count,"stable normalized lattices:",len(stable_spaces))
assert len(stable_spaces)==6

# First three basis columns over Z, supplemented by pi times those columns.
u=(1,1,1,0,0,0)
e0,e1,e2=[tuple(int(i==j) for i in range(6)) for j in F]
d02=(1,0,-1,0,0,0)
d12=(0,1,-1,0,0,0)
bases=((e0,e1,e2),(d02,d12,pi(e2)),(u,pi(e1),pi(e2)),(u,pi(d12),pi(pi(e2))))
# Test both inclusion and equality of the mod-3 lattice list.
expected=set()
for basis in bases:
    for _ in F:
        expected.add(span_mod_3(basis+tuple(map(pi,basis))))
        basis=tuple(map(Q,basis))
assert stable_spaces==expected
# Solve for the action on columns by exact row operations over Q.
def matrix_on_M(basis,g):
    cols=basis+tuple(map(pi,basis))
    rows=[list(map(Fraction,row)) for row in zip(*cols,*map(g,cols))]
    for k in range(6):
        r=next(j for j in range(k,6) if rows[j][k])
        rows[k],rows[r]=rows[r],rows[k]
        rows[k]=[a/rows[k][k] for a in rows[k]]
        for j in range(6):
            if j!=k:
                rows[j]=[a-rows[j][k]*b for a,b in zip(rows[j],rows[k])]
    assert all(a.denominator==1 for row in rows for a in row[6:])
    assert all(a%3==0 for row in rows[:3] for a in row[9:])
    return tuple(tuple(int(a)%3 for a in row[6:9]) for row in rows[:3])
def linear(A):
    return lambda v: tuple(sum(x*y for x,y in zip(row,v))%3 for row in A)
def minus_one(g):
    return lambda v:sub(g(v),v)
def representative(row,coords):
    C,A,B=coords
    return ((0,0,B),(C,C,A)) if row==2 else ((A,0,B),(C,0,-A%3))
def T(coords):
    C,A,B=coords
    return (C,(A-C)%3,(B-A-C)%3)
def R(coords):
    C,A,B=coords
    return (C,-A%3,B)
for row,basis in enumerate(bases,1):
    p,h,c=(linear(matrix_on_M(basis,g)) for g in (cycle,diag,actual_conjugation))
    N,D=minus_one(p),minus_one(h)
    cocycles={(x,y) for x,y in product(V,repeat=2) if N(N(x))==D(D(y))==zero and N(y)==D(x)}
    deltas={(N(v),D(v)) for v in V}
    print(f"Row {row}: {len(cocycles)} cocycles, {len(deltas)} coboundaries, {len(cocycles)//len(deltas)} classes")
    if row in (1,4):
        assert len(cocycles)==3*len(deltas)
        for x,y in cocycles:
            cx,cy=c(x),neg(c(h(h(y))))
            assert (sub(cx,x),sub(cy,y)) in deltas or (add(cx,x),add(cy,y)) in deltas
        continue
    q=linear(matrix_on_M(basis,Q))
    coord={}
    for coeff in V:
        x,y=representative(row,coeff)
        for a,b in deltas:
            pair=add(x,a),add(y,b)
            assert pair not in coord
            coord[pair]=coeff
    assert set(coord)==cocycles
    for (x,y),coeff in coord.items():
        assert coord[q(h(h(sub(x,y)))),q(y)]==T(coeff)
        assert coord[c(x),neg(c(h(h(y))))]==R(coeff)
        assert any(R(z) in (z,neg(z)) for z in (coeff,T(coeff),T(T(coeff))))
print("Verified both cohomology formulas on every cocycle.")

# Enumeration of the primitive reduced representatives up to boundary identifications.
for d,f in product((-3,-4),range(1,5)):
    D=d*f*f
    forms=[]
    for a in range(1,isqrt(-D//3)+1):
        for b in range(0,a+1):
            c,r=divmod(b*b-D,4*a)
            if not r and a<=c and gcd(a,b,c)==1:
                forms.append((a,b,c))
                assert not (0<b<a<c)
    print(D,forms)
