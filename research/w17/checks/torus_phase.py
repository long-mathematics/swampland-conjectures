"""Point-probe normal vectors and the sign on every pair of null spinors mod two."""
from itertools import combinations, product
from math import gcd
from sympy import Matrix, eye, zeros
import frame as f

def pair(a,b):
    return (a.T*f.H*b)[0]

def moment(a,b):
    return f.L*Matrix([pair(a,c*b) for c in cliffs])

def ann(a):
    return Matrix.hstack(*(c*a for c in cliffs))

def parity_correction(vecs):
    return sum((v.T*C*u)[0] for v,u in combinations(vecs,2))%2

cliffs=[f.cliff(y) for y in eye(8).columnspace()]
beta=f.x[4:,0]
p=f.cliff(zeros(4,1).col_join(beta))*f.k
b=-f.cx*p
point=eye(16)[:,15]
T=zeros(8)
T[4:,:4]=eye(4)
C=sum(((f.R**i).T*T*f.R**i for i in range(5)),zeros(8))%2
assert (C+C.T-f.L)%2==zeros(8)
assert (f.R.T*C*f.R-C)%2==zeros(8)
assert f.S.T*f.H*f.S==f.H

V=[moment(point,f.S**j*b) for j in range(5)]
W=[f.R**(-j)*v for j,v in enumerate(V)]
assert sum(V,zeros(8,1))==sum(W,zeros(8,1))==zeros(8,1)
assert all(ann(point)*v==zeros(16,1) and ann(b)*w==zeros(16,1) for v,w in zip(V,W))
assert [8-ann(point).col_join(ann(f.S**j*b)).rank() for j in range(5)]==[1,1,1,1,3]
assert [tuple(v[4:]) for v in V]==[(-1,-1,2,-1),(-2,3,-2,0),(2,0,-1,2),(1,-2,1,-1),(0,0,0,0)]
assert [gcd(*v) for v in V]==[1,1,1,1,0]
r=[(v.T*f.L*f.w)[0] for v in V]
assert r==[-6,-4,12,-2,0] and sum(i*j for i,j in enumerate(r))==14
assert parity_correction(V)==parity_correction(W)==0
assert f.integral(f.cw*f.Z*b-f.cx*f.theta)
q=f.C.inv()*Matrix([pair(point,f.cliff(x)*f.theta) for x in f.A.columnspace()])
sigma=Matrix([[0,0,0,-1],[1,0,0,-1],[1,0,-1,0],[0,1,-1,0]])
assert 5*q==-sigma**2*f.m
assert (q.T*f.C*f.m)[0]*5==1
assert -pair(point,f.cw*f.Z*b)*5==14
print("D0 against the sheet orbit: 4 simple normals, 1 rank-three kernel, phase 14/5.")
# Direct evaluation by representing a sign cocycle and arbitrary characters.
# The two cocycle sums already vanish by the bilinear law.
for a0,b0 in product(range(7),range(11)):
    a=Matrix([a0*(i+1)**2 for i in range(8)])/37
    y=Matrix([b0*(i+1)**3 for i in range(8)])/41
    d=[(v.T*f.L*a-w.T*f.L*y)[0]-j*r[j]/5 for j,(v,w) in enumerate(zip(V,W)) if v!=zeros(8,1)]
    assert (sum(1-2*(s%1) for s in d)/2)%1==f.sy.Rational(4,5)
print("All 77 rational position and Wilson tests passed, including coincident limits.")

# Every null residue is in the even split quadric in its own parity.
# Use row masks so this exhaustive check does not require a numerical solver.
def mask(v):
    return sum((int(x)%2)<<j for j,x in enumerate(v))
def matrows(X):
    return [mask(X.row(i)) for i in range(X.rows)]
def act(rows,x):
    return sum(((r&x).bit_count()%2)<<i for i,r in enumerate(rows))
def pure(ids):
    return [v for v in range(1,256)
            if f.q(sum((eye(16)[:,ids[j]] for j in range(8) if v>>j&1),zeros(16,1)))%2==0]
def signs(e,o):
    right=pure(o)
    left=pure(e)
    assert len(right)==len(left)==135
    dual=[matrows(f.R**(-i)) for i in range(5)]
    tr=[matrows((f.S**i).extract(o,o)) for i in range(5)]
    cy=matrows(C)
    Cx=[act(cy,x) for x in range(256)]
    # Coefficients of (a,c(e_i)b), then the split transpose.
    maps=[matrows((f.H*c).extract(e,o)) for c in cliffs[4:]+cliffs[:4]]
    columns={b:[act(M,b) for M in maps] for b in right}
    count=0
    for b in right:
        basis=[columns[act(J,b)] for J in tr]
        for a in left:
            pv=pw=z=0
            for j in range(5):
                v=act(basis[j],a)
                w=act(dual[j],v)
                z^=int(bool(v))^((pv&Cx[v]).bit_count()%2)^((pw&Cx[w]).bit_count()%2)
                pv^=v
                pw^=w
            assert z==pv==pw==0
            count+=1
    print(count,"ordered pairs: zero total half-period correction.")
signs(f.even,f.odd)
signs(f.odd,f.even)
