"""Variance powers, curl estimates and coherent displacements."""
from sympy import (Rational as Q, Matrix, diag, simplify, sqrt, symbols, integrate,
                   pi, oo, summation)
from itertools import product

L,D,b,t,r = symbols("L D b t r", positive=True)
# Weak L^3 gives O(L) scalar square integral on the shell before Caccioppoli.
assert (integrate(2*t*L**3,(t,0,1/L))+integrate(2*t/t**3,(t,1/L,oo))).simplify()==3*L
assert simplify(sqrt(L*D**2/L**2)*sqrt(L*D**2/(D*L)**2)-D/L)==0
assert simplify(sqrt(D**2/L)*sqrt(1/L)-D/L)==0
# Finite signed curl with a kernel. The test ignores every closed component.
vals = [-5,-2,0,1,7]
C = diag(*vals)
P = diag(*(int(v != 0) for v in vals))
om = diag(*map(abs,vals))
sgn = diag(*((v>0)-(v<0) for v in vals))
inv = diag(*(Q(1,abs(v)) if v else 0 for v in vals))
assert om*inv==P and C==sgn*om and sgn**2==P
for a in product((-1,0,1),repeat=len(vals)):
    u=Matrix(a)
    h=C*u
    assert (h.dot(inv*h))**2<=h.dot(h)*u.dot(P*u)
    assert (u.dot(om*u))**2<=u.dot(u)*h.dot(h)
# Transverse dyadic kernel and triangle estimate, uniform for each b.
assert simplify(integrate(2*pi*r*b*b/(1+b*r)**4,(r,0,oo))-pi/3)==0
j = symbols("j", integer=True, nonnegative=True)
assert simplify(summation(sqrt(L/(2**j*b)),(j,0,oo))-(2+sqrt(2))*sqrt(L/b))==0
# Canonical oscillator displacement of fixed field amplitude.
w,amplitude = symbols("w amplitude", positive=True)
n=amplitude**2/(2*w)
assert simplify(sqrt(2*w)*sqrt(n)-amplitude)==0
assert simplify((w*n).subs({amplitude:sqrt(L)/b,w:1/b})-L/(2*b*b))==0
assert simplify(n.subs({amplitude:sqrt(L)/b,w:1/b})-L/(2*b))==0
print("Averaged photon flux: variance, inverse curl, dyadic sum and occupation bounds passed.")
