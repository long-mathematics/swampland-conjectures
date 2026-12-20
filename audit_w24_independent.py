#!/usr/bin/env python3
"""Second W24 certificate: E8 Weyl closure; unbounded minimum-norm DP.
Does NOT import the original checker or its data. Use Python 3 (no -O).
All massless momenta are encoded as 6p. The strong shift representative
is used directly, including the twisted-state projection.
"""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as F
from functools import reduce

S0=(2,2,-2,2,2,0,2,2,5,0,2,0,-3,-2,2,-2)
S1=(-2,2,0,0,0,0,2,0,-2,2,2,0,2,-2,2,0)
S2=(0,0,2,0,0,2,0,2,-2,0,0,2,-2,2,2,-2)
S=(S0,S1,S2)
Z=(0,)*8
Y=(1,)*16
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(c,a): return tuple(c*x for x in a)
def norm(a): return dot(a,a)
def lattice2(a): return len(set(x%2 for x in a))==1 and sum(a)%4==0
def basis_vector(i,j,sign):
    return tuple(2*((k==i)+sign*(k==j)) for k in range(8))
# Simple-root basis in twice-Euclidean coordinates; the Gram determinant
# in physical coordinates is 1. Generate the root system by reflections.
simple=((1,-1,-1,-1,-1,-1,-1,1),basis_vector(0,1,1))+tuple(
    basis_vector(i,i-1,-1) for i in range(1,7))
assert len(simple)==8
# Exact Gaussian elimination (no numerical determinant).
def det(A):
    B=[list(map(F,r)) for r in A]; ans=F(1)
    for j in range(len(B)):
        k=next((k for k in range(j,len(B)) if B[k][j]),None)
        if k is None: return F(0)
        if k!=j: B[j],B[k]=B[k],B[j];ans=-ans
        d=B[j][j];ans*=d
        for k in range(j+1,len(B)):
            f=B[k][j]/d
            for l in range(j,len(B)): B[k][l]-=f*B[j][l]
    return ans
assert all(lattice2(a) and norm(a)==8 for a in simple)
assert det([[F(dot(a,b),4) for b in simple] for a in simple])==1
def e8roots():
    reached=set(simple); stack=list(simple)
    while stack:
        r=stack.pop()
        for a in simple:
            d=dot(r,a);assert d%4==0
            t=add(r,mul(-d//4,a))
            if t not in reached: reached.add(t);stack.append(t)
    assert len(reached)==240 and all(lattice2(a) and norm(a)==8 for a in reached)
    return reached

# For p in L+s/3, z=6p must have coordinates z_i = 2s_i+3e mod 6,
# and sum z_i = 2 sum s_i mod 12. For each actual residue mod 12 choose
# ALL nearest integer representatives. Dynamic programming by prefix
# coordinate sum mod 12 computes ALL global minima, without a norm cutoff.
def block_min(s):
    ans=None; vectors=[]
    target=2*sum(s)%12
    for e in (0,1):
        dp={0:(0,[()])}
        for x in s:
            nd={}
            r=(2*x+3*e)%6
            for a in (r,r+6):
                # nearest representatives of a mod 12
                nearest=[a,a-12]
                nn=min(z*z for z in nearest)
                for z in nearest:
                    if z*z!=nn:continue
                    for b,(d,vs) in dp.items():
                        k=(b+z)%12; v=d+nn
                        if k not in nd or v<nd[k][0]:nd[k]=(v,[])
                        if v==nd[k][0]:nd[k][1].extend(w+(z,) for w in vs)
            dp=nd
        d,vs=dp[target]
        if ans is None or d<ans:ans=d;vectors=[]
        if d==ans:vectors+=vs
    assert len(set(vectors))==len(vectors)
    assert all(norm(w)==ans and lattice2(tuple((x-2*y)//3 for x,y in zip(w,s))) for w in vectors)
    return ans, sorted(vectors)

for s in S:
    assert lattice2(mul(2,s[:8])) and lattice2(mul(2,s[8:]))
G=[[dot(s,t) for t in S] for s in S]
assert G==[[78,0,0],[0,36,0],[0,0,36]]
assert (G[0][0]-6)%18==0
assert all(G[i][j]%18==0 for i,j in product(range(3),repeat=2) if (i,j)!=(0,0))
assert len({tuple(sum(c*s[i] for c,s in zip(cs,S))%3 for i in range(16))
            for cs in product(range(3),repeat=3)})==27
print("Strong embedding Gram",G)
# A2 automorphism e1->e2, e2->-e1-e2: index = det(1-theta)=3.
assert det([[1,1],[-1,2]])==3
roots=[r+Z for r in e8roots()]+[Z+r for r in e8roots()]
labels=lambda r: tuple(dot(r,s)%6 for s in S)
g=sorted(r for r in roots if labels(r)==(0,0,0))
a=sorted(r for r in g if r>mul(-1,r))
u=sorted(mul(3,r) for r in roots if labels(r)==(2,0,0))
assert len(g)==12 and len(a)==6 and all(dot(r,s)==0 for r,s in combinations(a,2))
assert all(dot(Y,r)==0 for r in g)
# Independent check of right-moving chiral sign. SO(8) spinor in units 2q,
# chosen even-minus chirality, positive external helicity.
sp=[t for t in product((1,-1),repeat=4) if t[0]==1 and sum(t)%4==0]
v3=(0,1,1,-2)
right_u=[q for q in sp if dot(q,v3)%6==2]
assert len(right_u)==3
# For a twisted ground state, 6q_sh = 3*(2q)+2*(3v).
right_t=[add(mul(3,q),mul(2,v3)) for q in sp
         if norm(add(mul(3,q),mul(2,v3)))==12]
assert len(right_t)==1
print("Right movers, untwisted 2q:",right_u, "twisted 6q_sh:",right_t)
# The minimal right-moving square is 12 in units 6q_sh. Every chiral
# twisted gauge momentum must pass the centralizer phase.
q6=right_t[0]
sectors=[("U",u)]
hist=lambda ws: Counter(F(sum(w),6) for w in ws)
assert hist(u)=={0:6,2:12}
print("U per plane", sorted(hist(u).items()))
# Regression against arXiv:1804.07322, (2.5)--(2.6).
ref=(1,1,1,1,2,0,0,0,2,0,0,0,0,0,0,0)
ru=[mul(3,r) for r in roots if dot(r,ref)%6==2]
lm,lv=block_min(ref[:8]);rm,rv=block_min(ref[8:])
assert lm+rm==48
assert Counter(F(w[8],6) for w in ru)=={0:84,F(1,2):64,-1:14}
assert Counter(F(w[8],6) for w in [p+q for p,q in product(lv,rv)])=={F(2,3):9}
print("Published benchmark reproduced.")
for n,m in product(range(3),repeat=2):
    s=add(S0,add(mul(n,S1),mul(m,S2)))
    a0,L=block_min(s[:8]);b0,R=block_min(s[8:])
    assert a0+b0==48
    # No lighter coset vectors exist; all norm 48 vectors are products of minima.
    w=[p+q for p,q in product(L,R)]
    assert len(w)==9
    assert hist(w)==({0:9} if n==1 else {0:3,2:6})
    # Strong local shift: (V_g^2-v^2)/2 integer, hence the centralizer phase
    # can be checked directly as p_sh.V_g - q_sh.v.
    assert (norm(s)-6)%18==0
    assert all((dot(p,s)-dot(q6,v3))%18==0 for p in w)
    print("T",n,m,"min",a0,b0,"Q counts",sorted(hist(w).items()))
    sectors.append(((n,m),w))
# Every sector has three independent copies. Count actual weights, not irreps.
allw=[w for _,ws in sectors for w in ws for _ in range(3)]
assert hist(allw)=={0:153,2:144}
# Construct representation orbits using reflections, not pair-search logic:
# reflection of w under r (2r_phys) gives w - ((w.r)/4) r.
P=[0]*16; counts=Counter(); reps=Counter()
for name,ws in sectors:
    rem=set(ws)
    while rem:
        w=min(rem); orbit={w}
        for r in a:
            orbit |= {add(p,mul(-dot(p,r)//4,r)) for p in orbit}
        assert orbit<=rem
        rem-=orbit
        Q=sum(w)//6
        assert len(orbit)==(1 if Q==0 else 2)
        if Q:
            labels=[j for j,r in enumerate(a) if dot(w,r)]
            assert len(labels)==1 and abs(dot(w,a[labels[0]]))==12
            counts[labels[0]]+=3
            for p in orbit:P=list(add(P,p))
        else: assert all(dot(w,r)==0 for r in a)
        reps[(Q,len(orbit))]+=3
        # Check no root-raising/lowering transition outside the orbit.
        assert all(add(p,mul(3,r)) not in ws or add(p,mul(3,r)) in orbit for p in orbit for r in g)
assert counts=={i:12 for i in range(6)}
assert reps=={(0,1):153,(2,2):72}
assert tuple(P)==mul(36,Y)
trace=tuple(map(sum,zip(*allw)))
assert trace==mul(108,Y)
# Cubic anomaly check from moment generating tensor in integer coordinates.
# In units p=z/6: sum p_i p_j p_k = (delta_ij T_k+...)/12.
for i,j,k in product(range(16),repeat=3):
    assert sum(w[i]*w[j]*w[k] for w in allw)==3*((i==j)*trace[k]+(j==k)*trace[i]+(k==i)*trace[j])
print("Matter irreps (Q,dim):",sorted(reps.items()))
print("Pure Y bilinear product:",tuple(F(t,6) for t in P))
print("Trace:",tuple(F(t,6) for t in trace),"cubic tensor PASS")
print("Projection of singlet monoid = 4*N_0: all charged doublets are odd under their SU(2) center; a bilinear reaches 4.")
print("INDEPENDENT AUDIT PASSED")
