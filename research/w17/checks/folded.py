"""Cylinder reflection, period conversion and signed trace normalization."""
import sympy as s
from itertools import product

for eta in (-1,1):
    # Folded G(w) is -i eta Gbar(-w). Both terms in G G have odd poles.
    for exponent in (1,3):
        assert (-s.I*eta)**2*(-1)**exponent==1
# Reversing a reflected block when moving one extra odd mode through it.
for n in range(20):
    assert (-1)**(n*(n-1)//2)*(-1)**n==(-1)**(n*(n+1)//2)
# After denominator clearing select the raising chirality before shifting
# the indices by the nonnegative exponents in a monomial.
for k in product(range(-4,5),repeat=3):
    for alpha in ((0,0,0),(3,1,0),(4,7,1),(1,0,11)):
        energy=sum((1 if a>0 else -1)*(a+b) for a,b in zip(k,alpha))
        assert energy>=sum(map(abs,k))-sum(alpha)
print("Reflection signs and post-clearing energy estimate passed.")

t,J,c,w=s.symbols("t J c w",positive=True)
pi=s.pi
k=2*pi**2
Z=s.exp(-k*J/t)
rho=2*pi/t
one=-rho**2/2*J*Z
time=rho**4/4*J**2*Z
# Sum over edges for w f(w), with horizontal and vertical averages.
vert=s.symbols("vert")
relation=t*2*pi*s.I*vert-2*pi*s.I*t*time-2*pi*s.I*2*one
space=s.solve(relation,vert)[0]
assert s.simplify(one+s.diff(Z,t))==0
assert s.simplify(space-s.diff(Z,t,2))==0
assert s.simplify(space-time-2*one/t)==0
assert s.simplify(space+2*s.diff(one,t)+s.diff(Z,t,2))==0
# Exponential plane-to-cylinder map. Leading G G pole supplies
# the constant -c/12 in the first-order pole next to twice L0.
factor=2*c/(3*(2*s.sinh(w/2))**3)
assert s.residue(factor,w,0)==-c/12
print("Period conversion, zero variance and Ramond vacuum shift checked.")

L,beta=s.symbols("L beta",positive=True)
G=s.symbols("G")
D=s.sqrt(pi/L)*G
assert s.simplify(s.diff(D,L)+D/(2*L))==0
assert s.simplify(s.sqrt(L)*D-s.sqrt(pi)*G)==0
F=-D*beta**s.Rational(3,2)/(2*L)
assert s.simplify(-2*(beta/L)**(-s.Rational(3,2))*F-s.sqrt(L)*D)==0
print("The oriented cylinder and width-insertion factors agree.")
