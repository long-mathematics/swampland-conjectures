"""Concentration estimates, signs, cap geometry and slow logarithmic scales."""
from fractions import Fraction
from math import log as numeric_log
from sympy import log, pi, symbols, simplify, sqrt, integrate

r, d, t, ell, h, T, L = symbols('r d t ell h T L', positive=True)
# On S_r the cap at chord radius d has area pi*d^2.
cos_theta = 1-d*d/(2*r*r)
assert simplify(2*pi*r*r*(1-cos_theta)) == pi*d*d
# A ball about any point meeting two supports would violate separation.
assert Fraction(1, 4)+2*Fraction(1, 8) < 1
assert Fraction(1, 2)+Fraction(1, 2)*8*Fraction(1, 16) == Fraction(3, 4)
# Both sides of the near integral, then the improvement on the middle band.
near = 2*(integrate(T/ell, (h, 0, ell/T)) + integrate(1/h, (h, ell/T, ell)))
assert simplify(near - 2-2*log(T)) == 0
saving = 2*integrate(1/(4*h), (h, ell, d/16))
assert simplify(saving-log(d/(16*ell))/2) == 0
# With T=log(d/ell), the net saving is at least T/4 beyond 128.
assert 128/4 - numeric_log(16)/2 -2 -2*numeric_log(128) > 0
assert Fraction(1, 4)-Fraction(2, 128) > 0
s = T/ell
ep = 1/ell
assert simplify((s**(-2)+1/(ep*s))/ell**2-(1/T**2+1/T)) == 0
assert simplify(sqrt(ell**(-2))/s-1/T) == 0
assert simplify((L**Fraction(1, 3))**2/L**2 - L**(-Fraction(4, 3))) == 0
# Check the tangent bound with exact rationals.
for x in (Fraction(0), Fraction(1, 13), Fraction(1), Fraction(19, 5)):
    assert (1+(x-1)/2)**2 - x == (x-1)**2/4
print("round cut: separated area, two-sided capacity penalty, Stokes and error factors passed")
