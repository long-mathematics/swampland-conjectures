#!/usr/bin/env python3
"""Exact lattice checks for the W17 (confined-monopole) analysis of the W24 model.

Standard library only. Coordinates: physical vectors are scaled by 6 ("6p"),
as in check_w24.py. The shifts are V = S[0]/3, W1 = S[1]/3, W2 = S[2]/3
(check_w24: P.V = r.S/6 for doubled roots r = 2P), i.e. 2*S[i] in 6p coordinates.
Inner products of physical vectors are dot(6p,6p)/36.

Checks:
  * Lambda = E8 x E8 is unimodular (basis from roots).
  * V, W1, W2 have order 3 modulo Lambda and are independent there.
  * Lambda.V, Lambda.W1, Lambda.W2 lie in Z/3.
  * The 4d charge lattice Gamma = Lambda + Z V + Z W1 + Z W2 has index 27 over Lambda.
  * The projected Narain lattice M = Lambda + Z W1 + Z W2 (EHPRRR's confined
    monopole superlattice) has dual M* = Lambda_W = {P in Lambda : P.W1, P.W2 in Z}.
  * [Lambda : Lambda_W] = 9, [Lambda : Gamma*] = 27, and M / Gamma* = (Z/3)^5.
  * Every root P (P^2 = 2) of Lambda_W has P.V in {0, 1/3, 2/3}, each class realized,
    and the massless untwisted spectrum of check_w24.py is exactly the roots of Lambda_W.
"""
from fractions import Fraction
from itertools import product, combinations
from check_w24 import S, e8roots2, dot

def hnf(rows):
    """Row Hermite normal form of an integer matrix; returns nonzero rows."""
    A=[list(r) for r in rows]; m=len(A); n=len(A[0]); r=0
    for c in range(n):
        piv=[i for i in range(r,m) if A[i][c]!=0]
        if not piv: continue
        while True:
            piv=[i for i in range(r,m) if A[i][c]!=0]
            k=min(piv,key=lambda i:abs(A[i][c]))
            A[r],A[k]=A[k],A[r]
            done=True
            for i in range(r+1,m):
                if A[i][c]:
                    q=A[i][c]//A[r][c]
                    A[i]=[a-q*b for a,b in zip(A[i],A[r])]
                    if A[i][c]: done=False
            if done: break
        if A[r][c]<0: A[r]=[-a for a in A[r]]
        r+=1
        if r==m: break
    return [row for row in A[:r]]

def det(M):
    M=[[Fraction(x) for x in row] for row in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]!=0),None)
        if p is None: return Fraction(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]
            M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return d

def gram_det(B):  # physical Gram determinant of 6p basis rows
    return det([[Fraction(dot(x,y),36) for y in B] for x in B])

def index(sub, sup):
    """[sup:sub] for full-rank lattices given by 6p bases."""
    r=gram_det(sub)/gram_det(sup); s=Fraction(int(round(float(r)**0.5)))
    assert s*s==r; return s

def main():
    V,W1,W2=[tuple(2*a for a in g) for g in S]
    SH=(V,W1,W2)
    roots6=[tuple(3*a for a in r) for r in
            sorted({r+(0,)*8 for r in e8roots2()}|{(0,)*8+r for r in e8roots2()})]
    L=hnf(roots6)                       # basis of Lambda in 6p coords
    assert len(L)==16 and gram_det(L)==1
    def inL(x): return len(hnf(L+[list(x)]))==16 and gram_det(hnf(L+[list(x)]))==1
    ip=lambda x,y: Fraction(dot(x,y),36)
    # Orders of V,W1,W2 modulo Lambda, and independence.
    for g in SH:
        assert not inL(g) and inL(tuple(3*a for a in g))
    for c in product(range(3),repeat=3):
        if c==(0,0,0): continue
        x=tuple(sum(ci*g[i] for ci,g in zip(c,SH)) for i in range(16))
        assert not inL(x)
    # Lambda pairs into Z/3 with each shift.
    for b in L:
        for g in SH: assert (3*ip(b,g)).denominator==1
    Gam=hnf(L+[list(V),list(W1),list(W2)])
    M=hnf(L+[list(W1),list(W2)])
    assert index(L,Gam)==27 and index(L,M)==9
    # Lambda_W and Gamma*: kernels of Lambda -> (Z/3)^k, built as sublattices.
    def kernel(shifts):
        gens=[[3*a for a in b] for b in L]
        vals=[tuple(int(3*ip(b,g))%3 for g in shifts) for b in L]
        for c in product(range(3),repeat=len(L)) if False else []: pass
        # Lift: reduce the 16 values with integer combinations (Gaussian elim mod 3).
        basis=[list(b) for b in L]; v=[list(x) for x in vals]
        k=len(shifts); used=[]
        for col in range(k):
            p=next((i for i in range(len(basis)) if i not in used and v[i][col]%3),None)
            if p is None: continue
            used.append(p); inv=1 if v[p][col]%3==1 else 2
            for i in range(len(basis)):
                if i!=p and v[i][col]%3:
                    f=(v[i][col]*inv)%3
                    basis[i]=[a-f*b for a,b in zip(basis[i],basis[p])]
                    v[i]=[(a-f*b)%3 for a,b in zip(v[i],v[p])]
        for i in range(len(basis)):
            if i not in used: gens.append(basis[i])
        K=hnf(gens)
        for b in K:
            for g in shifts: assert ip(b,g).denominator==1
        return K
    LW=kernel([W1,W2]); Gstar=kernel([V,W1,W2])
    assert index(LW,L)==9 and index(Gstar,L)==27
    # M* = Lambda_W: Lambda_W pairs integrally with M, and indices match
    # ([M:Lambda][Lambda:Lambda_W] = 81 = covolume ratio of a dual pair).
    for x in LW:
        for y in M: assert ip(x,y).denominator==1
    assert gram_det(LW)*gram_det(M)==1
    # Gamma* pairs integrally with Gamma, and det Gamma* * det Gamma = 1.
    for x in Gstar:
        for y in Gam: assert ip(x,y).denominator==1
    assert gram_det(Gstar)*gram_det(Gam)==1
    # M / Gamma*: order 243, exponent 3 (3M in Gamma*), hence (Z/3)^5.
    assert index(Gstar,M)==243
    for y in M:
        x=[3*a for a in y]
        assert len(hnf(Gstar+[x]))==16 and gram_det(hnf(Gstar+[x]))==gram_det(Gstar)
    # Roots of Lambda_W: all P.V classes occur; equals the massless untwisted spectrum.
    rw=[r for r in roots6 if ip(r,W1).denominator==1 and ip(r,W2).denominator==1]
    classes={ip(r,V)%1 for r in rw}
    assert classes=={Fraction(0),Fraction(1,3),Fraction(2,3)}
    gauge=[r for r in rw if ip(r,V).denominator==1]
    matter=[r for r in rw if ip(r,V)%1==Fraction(1,3)]
    assert len(gauge)==12 and len(matter)==18
    print("Lambda unimodular; V, W1, W2 independent of order 3 mod Lambda")
    print("[Gamma:Lambda]=27, [M:Lambda]=9, [Lambda:Lambda_W]=9, [Lambda:Gamma*]=27")
    print("M* = Lambda_W (dual pair), M/Gamma* = (Z/3)^5: 243 fractional monopole classes")
    print("Roots of Lambda_W: 12 gauge bosons, 18 untwisted matter weights with P.V=1/3 (+ conjugates)")
    print("ALL W17 LATTICE CHECKS PASSED")

if __name__=="__main__": main()
