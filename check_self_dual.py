"""Exact tensor calculations for the Legendre counterexample (standard library)."""
from fractions import Fraction
from itertools import product
from math import comb

words = list(product(range(2), repeat=4))
def comp(w): return tuple(1-x for x in w)
def pair(w, z):
    return (-1)**sum(w) if z == comp(w) else 0
def norm(v):
    return sum(a*b*pair(w,z) for w,a in v.items() for z,b in v.items())
def symmetric(k): return {w:1 for w in words if sum(w)==k}
def weil_formal(v):
    # C e=a f, C f=-a^{-1} e: every word here has a^0.
    assert all(sum(w)==2 for w in v)
    return {comp(w):a for w,a in v.items()}
v=symmetric(2)
w={(0,0,1,1):1,(1,1,0,0):1}
assert weil_formal(v)==v and norm(v)==6
assert weil_formal(w)==w and norm(w)==2
assert sum(w.values())==2
for k in range(5):
    for j in range(5):
        assert sum(pair(x,y) for x in symmetric(k) for y in symmetric(j)) == (
            (-1)**k*comb(4,k) if j==4-k else 0)
# Symmetric polynomial basis e^(4-k) f^k. Columns are U-I, L-I,
# with e->e, f->f+2e and e->e-2f, f->f respectively.
A=[]
for i in range(5):
    A.append([Fraction(comb(k,i)*2**(k-i) if i<k else 0) for k in range(5)])
for i in range(5):
    A.append([Fraction(comb(4-k,i-k)*(-2)**(i-k) if i>k else 0) for k in range(5)])
rank=0
for col in range(5):
    piv=next((j for j in range(rank,len(A)) if A[j][col]),None)
    if piv is None: continue
    A[rank],A[piv]=A[piv],A[rank]
    p=A[rank][col]
    A[rank]=[x/p for x in A[rank]]
    for j in range(rank+1,len(A)):
        f=A[j][col]
        A[j]=[a-f*b for a,b in zip(A[j],A[rank])]
    rank+=1
assert rank==5
print('Self-dual tensor norms 6 and 2, Gram matrix, and common fixed-space rank 0 verified.')
