"""Symbolic and exact checks for a transverse negative Yang--Mills variation."""
from fractions import Fraction as F

import sympy as S

r, t, ell, b = S.symbols("r t ell b", real=True, positive=True)
d = t-ell
eta, v = (S.Function(name)(r) for name in ("eta", "v"))
f = r**(-d)*eta
# Components have angular labels -ell and -(ell+2) in a parallel Cartesian frame.
minus = S.diff(f, r)+d*f/r
plus = S.diff(v, r)+(2-d)*v/r
assert S.simplify(minus-r**(-d)*S.diff(eta, r)) == 0
assert S.simplify((minus+plus)*r**(2-d)-S.diff(v*r**(2-d), r)
                  -r**(2-2*d)*S.diff(eta, r)) == 0
assert S.simplify(r*r**(2-2*b)*minus**2
                  -r**(1-2*(d+b-1))*S.diff(eta, r)**2) == 0

# Check the two real Lie algebra components against the circular polarizations.
x, y, u, w = S.symbols("x y u w", real=True)
wx, wy = x+S.I*y, u+S.I*w
sq = lambda z: S.expand(z*S.conjugate(z))
assert sq(wx+S.I*wy)-sq(wx-S.I*wy) == -4*(x*w-y*u)
assert sq(wx+S.I*wy)+sq(wx-S.I*wy) == 2*(sq(wx)+sq(wy))

# A cutoff and a dilation by two. The derivative moment scales by q.
q, l = S.symbols("q l", real=True)
a, c = q/(q-1), -1/(q-1)
assert S.cancel(a+c) == 1 and S.cancel(a+c*q) == 0
assert S.cancel(a*a+l*c*c-(q*q+l)/(q-1)**2) == 0

# Unit core, t=1/7. For the piecewise linear profile the cost per 2*pi
# is bounded by (3/2)*(q^2+1)/(q-1)^2 times the radial scale factor.
assert 2**12 > 3**7  # q=2**(12/7)>3
assert S.expand(5*(q-1)**2-2*(q*q+1)-(3*q-1)*(q-3)) == 0
cost = F(3, 2)*F(5, 2)
gain = F(1, 14)
assert (2**21)**2 == 64**7
assert cost/64 < gain
print("Polarizations, transverse correction and annular cost verified.")
print("At flux 1/7, flat and threshold examples have negative margin at least",
      gain-cost/64, "in units of 2*pi.")
