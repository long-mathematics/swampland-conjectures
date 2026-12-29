"""Regulated eta, width transport and explicit open towers."""
from math import sqrt, exp, ceil, erfc, pi, sin
import sympy as s
from itertools import product

L,t,x=s.symbols("L t x", positive=True)
q=s.Function("q")(L)
# Work on either side of a crossing with the same smooth lift.
eta=s.Rational(1,2)-s.erf(s.sqrt(t)*q)/2
assert s.simplify(s.diff(eta,L)+s.sqrt(t/s.pi)*s.diff(q,L)*s.exp(-t*q*q))==0
assert s.simplify(s.diff(eta,t)+q*s.exp(-t*q*q)/(2*s.sqrt(s.pi*t)))==0
a,u=s.symbols("a u",positive=True)
assert s.simplify(s.integrate(s.sqrt(t)*t**(-s.Rational(3,2))*s.exp(-a*L/t),
                                (L,u*t,s.oo))-s.exp(-a*u)/a)==0
print("Regulated derivatives, sign at crossings and integrated width tail checked.")

# Single fermionic oscillator at energy e paired with a boson. The signed
# oscillator trace has neither a constant correction nor positive powers.
for n in range(1,9):
    # Fix the positive combined occupancies. Each mode permits two parities.
    net=0
    for m in product(range(2),repeat=n):
        net+=(-1)**sum(m)
    assert net==0

# For the tower D=(n+d)/sqrt(L) the error in eta modulo one is bounded by
# sum exp(-pi² k² L/t)/(pi k). Use the Fourier series of its derivative.
def regulated(d,aspect):
    d=d%1
    N=ceil(sqrt(80*aspect))+3
    return sum((1 if n+d>=0 else -1)*erfc(abs(n+d)/sqrt(aspect))/2
               for n in range(-N,N+1))
for aspect in (0.1,0.5,1.,3.,10.,20.):
    for d in (0.,.01,.2,.5,.7,.97):
        tail=sum(exp(-pi*pi*k*k*aspect)*sin(2*pi*k*d)/(pi*k) for k in range(1,25))
        assert abs(regulated(d,aspect)-(.5-d-tail))<2e-14
r=[-6,-4,12,-2]
for off in ([0,0,0,0],[.1,.3,.7,-1.1],[.2,.13,.11,-.44]):
    val=sum(regulated(h-j*c/5,8.) for j,(h,c) in enumerate(zip(off,r)))%1
    assert abs(val-.8)<2e-14
print("The analytic Poisson expansion agrees with 36 tower evaluations and three orbit sums.")

# Varying a Wilson value with width can violate the displacement bound even
# while Tr(D exp(-t D²)) remains exponentially small. The unsuppressed term
# of Tr(dD/dL exp(-t D²)) comes from d'(L) times the unsigned trace.
d=s.Function("d")(L)
D=(x+d)/s.sqrt(L)
assert s.simplify(s.diff(D,L)+D/(2*L)-s.diff(d,L)/s.sqrt(L))==0
print("A drifting intercept makes the width insertion differ from the signed trace.")
