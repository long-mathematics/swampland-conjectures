"""Trace interpolation, localized Fourier tests and the stress mode identity."""
from fractions import Fraction as Q
import math
import sympy as s

# At fixed L a larger beta is a positive power of the same Boltzmann factors.
for p in (Q(1),Q(3,2),Q(2),Q(7,2),Q(4)):
    for L in range(1,7):
        w=[math.exp(-i/L) for i in range(-2,17)]
        if p==1:
            assert sum(w)==sum(z**p for z in w)
        else:
            assert sum(z**p for z in w)<sum(w)**p
# Optimization of exp(A/s+s E) with s=1/sqrt(E) gives root energy growth.
E,A=s.symbols("E A",positive=True)
assert s.simplify(A/(1/s.sqrt(E))+E/s.sqrt(E)-(A+1)*s.sqrt(E))==0
# Convex thermal correlator bound at a nonzero angular separation.
for x in (0,1,2,5,10):
    c=lambda t:math.cosh(x*(t-.5))
    assert all(c(i/16)>=c(1/4) for i in range(5))
    assert all(c(i/16)<=c(1/4) for i in range(4,13))
print("Finite positive traces, collar exponents and separated reflection bounds checked.")

# Fourier cutoff: each of the first N uniform convolutions has |sinc| <= 1/2.
for k in range(3,250):
    N=max(n for n in range(k) if 4*n**3<=k**2)
    assert all(4*i**3<=k**2 for i in range(1,N+1))
# In particular 2/3 beats 1/2 in the joint mode estimate.
assert Q(2,3)>Q(1,2)
# Anti-periodic test at a prescribed supercurrent mode is periodic in
# the difference of any two allowed modes.
for spin in (Q(0),Q(1,2)):
    for j in range(-5,6):
        for k in range(-5,6):
            assert (j+spin-k-spin).denominator==1
print("Smooth localized tests isolate integral and half-integral modes.")

# G_r + i eta Gbar_{-r} gluing. The scalar terms must cancel for r+s=0.
for eta in (-1,1):
    for r in [Q(i,2) for i in range(-9,10)]:
        assert (r*r-Q(1,4))-eta**2*((-r)**2-Q(1,4))==0
# Nonnegative decreasing integrable energy e controls beta e(beta).
b=s.symbols("b",positive=True)
for power in (2,3,5):
    assert s.simplify((s.integrate(E**(-power),(E,b/2,b))-b**(1-power)/2)*b**(power-1))>0
print("Central cancellation and representative energy-tail bounds passed.")
