"""Finite checks for the sewing estimates and a nonuniform-degeneration example."""
from fractions import Fraction as Q
from itertools import product
from math import exp, sqrt
import sympy as s

# Boundary circles in the reflected double. A free boundary arc gives
# one doubled circle. A whole boundary contributes two circles.
for nc,na,nb in product(range(5),repeat=3):
    closed_circles=2*nc+na+nb
    assert Q(closed_circles,2)==nc+Q(na+nb,2)
    # A stack of k labels on one boundary feeds the HS square once per arc.
    for k in (1,2,5):
        assert k**closed_circles==(k**nc)**2*k**na*k**nb
# Chan-Paton multiplication tensor, in matrix units, and its HS norm.
for a,b,c in product(range(1,5),repeat=3):
    N=sum((i==n)*(j==k)*(l==m) for i,j,k,l,m,n in
          product(range(a),range(b),range(b),range(c),range(c),range(a)))
    assert N==a*b*c
print("Reflection exponents and the three-label disk scaling passed.")

# The discarded tail obeys
# the half-collar bound including one self-contraction.
t=s.Symbol("t",positive=True)
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))
def norm(v):
    return sqrt(dot(v,v))
eps=.17
weights=[0,.25,.25,.4,.5,1,2,3,4,9,10,12]
for cutoff in range(12):
    j=[i for i,w in enumerate(weights) if w>cutoff]
    trace=sum(exp(-eps*weights[i]) for i in j)
    assert trace<=exp(-eps*cutoff/2)*sum(exp(-eps*w/2) for w in weights)
    x=[(i-3)*exp(-eps*w) for i,w in enumerate(weights)]
    assert norm([x[i] for i in j])<=exp(-eps*cutoff)*norm([i-3 for i in range(len(x))])
print("Single-leg and traced tails checked.")

# An arbitrary length core integral can escape collar control at low energy.
u,L=s.symbols("u L",positive=True)
f=u*s.exp(-u*t)
assert s.integrate(f,(t,0,s.oo))==1
assert s.limit(s.integrate(f,(t,0,L)),u,0,dir="+")==0
for handles,holes in product(range(5),range(1,7)):
    gs,g=s.symbols("gs g",positive=True)
    ratio=gs**(2*handles+holes-2)*g**holes/(g/gs)
    assert s.simplify(ratio-gs**(2*handles)*(gs*g)**(holes-1))==0
print("Perturbative powers and long-neck countertest passed.")
