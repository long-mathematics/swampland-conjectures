#!/usr/bin/env python3
"""Exact strengthened W24 charge-monoid certificate (Python stdlib).
Coordinates are 6 times Euclidean momenta; roots in twice-root units.
Run both original scripts separately as well. This script reconstructs
two spectra by their independent algorithms and performs integral
row reduction, preserving the row lattice by unimodular operations.
"""
from itertools import product, combinations_with_replacement
from collections import Counter
import check_w24 as c
import audit_w24_independent as d

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(a,x): return tuple(a*b for b in x)
def dot(x,y): return sum(a*b for a,b in zip(x,y))
Y=(1,)*16
Z=(0,)*8

def row_basis(rows):
    """Row echelon basis of the integer lattice, not its saturation."""
    A=list(map(list,rows)); k=0
    for j in range(16):
        r=next((r for r in range(k,len(A)) if A[r][j]),None)
        if r is None:continue
        A[k],A[r]=A[r],A[k]
        for r in range(k+1,len(A)):
            while A[r][j]:
                q=A[r][j]//A[k][j]
                A[r]=[a-q*b for a,b in zip(A[r],A[k])]
                if A[r][j]: A[k],A[r]=A[r],A[k]
        if A[k][j]<0:A[k]=[-a for a in A[k]]
        k+=1
    assert all(not any(r) for r in A[k:])
    return list(map(tuple,A[:k]))

def member(x,B):
    x=tuple(x)
    for b in B:
        j=next(j for j,c in enumerate(b) if c)
        q,r=divmod(x[j],b[j])
        if r:return False
        x=sub(x,mul(q,b))
    return not any(x)

def check(roots,sectors):
    rs=sorted(r for r in roots if next(x for x in r if x)>0)
    assert len(rs)==6 and all(dot(r,Y)==0 for r in rs)
    W=[w for _,ws in sectors for w in ws]
    assert Counter(map(sum,W))=={0:51,12:48}
    N=[w for w in W if sum(w)==0]
    assert len(set(N))==51
    assert all(dot(w,r)==0 for w in N for r in rs)
    assert tuple(map(sum,zip(*N)))==(0,)*16
    B=row_basis(N); assert len(B)==9
    assert all(member(n,B) for n in N)
    # Independent charge generators: positive weight from each doublet
    # (each local species comes in three copies). Invariant bilinears
    # can use two copies of the same species or two different ones.
    byroot=[[] for _ in rs]
    for sec,ws in sectors:
        for w in ws:
            if sum(w)==0: continue
            h=[dot(w,r) for r in rs]
            assert sum(abs(a) for a in h)==12
            if -12 in h:continue
            j=h.index(12)
            v=sub(w,mul(3,rs[j]))
            assert v in ws and sum(v)==12
            byroot[j].append(w)
    assert list(map(len,byroot))==[4]*6
    P=[sub(add(x,y),mul(3,r)) for r,ws in zip(rs,byroot)
       for x,y in combinations_with_replacement(ws,2)]
    assert len(P)==len(set(P))==60
    assert all(sum(p)==24 and all(dot(p,r)==0 for r in rs) for p in P)
    b=P[0]
    assert all(member(sub(p,b),B) for p in P)
    assert member(sub(mul(2,b),mul(3,Y)),B)
    assert not member(sub(mul(2,b),Y),B) # nonzero Y-charge
    # Direct six-field certificate, 2 doublet bilinears and 2 neutral fields.
    p1=(1,1,-1,1,1,3,1,1,1,3,1,3,3,-1,1,5)
    p2=(2,2,-2,2,2,6,2,2,5,3,-1,-3,3,1,-1,1)
    n1=(0,0,0,0,0,0,0,0,-3,-3,3,3,-3,3,3,-3)
    n2=(0,0,6,0,0,-6,0,0,0,0,0,0,0,0,0,0)
    assert p1 in P and p2 in P and n1 in N and n2 in N
    assert add(add(p1,p2),add(n1,n2))==mul(3,Y)
    # Pure Y charge Q=4 would be (3/2)Y, nonintegral in 6p units.
    # Thus Q on pure-Y monoid is 8*N_0, and Q(M)=4*N_0.
    # The projected lattice includes the neutral lattice with index 2:
    # twice projected b belongs to N, while projected b is half-integral.
    print('51 neutral species, sum zero, integer lattice rank 9')
    print('24 doublet species; all 60 possible bilinears congruent modulo L0')
    print('M = L0 + N_0 b; Q(b)=4; pure Y monoid = N_0*(Y/2)')
    print('Projection onto Y-perp is a lattice extending L0 by index 2')
    print('Direct Y/2 witness:',p1,p2,n1,n2)
    return set(N),set(P),B

R=sorted({r+Z for r in c.e8roots2()}|{Z+r for r in c.e8roots2()})
G=[r for r in R if all(dot(r,s)%6==0 for s in c.S)]
U=[mul(3,r) for r in R if dot(r,c.S[0])%6==2 and all(dot(r,s)%6==0 for s in c.S[1:])]
S=[('U',U)]+[((n,m),c.twisted6(add(c.S[0],add(mul(n,c.S[1]),mul(m,c.S[2]))))) for n,m in product(range(3),repeat=2)]
N1,P1,B1=check(G,S)
N2,P2,B2=check(d.g,d.sectors)
assert N1==N2 and P1==P2
assert all(member(b,B2) for b in B1) and all(member(b,B1) for b in B2)
print('ALL STRENGTHENED MONOID CHECKS PASSED')
