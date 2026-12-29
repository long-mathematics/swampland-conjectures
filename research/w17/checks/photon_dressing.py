"""Divergence-free current subtraction, scale exponents and trace comparisons."""
from sympy import Rational as Q, pi, symbols, simplify, integrate, sqrt, limit, oo

a,b,d,r,t,L,g,z = symbols("a b d r t L g z", positive=True)
assert simplify((a**-3-b**-3)+(a-b)*(a*a+a*b+b*b)/(a*b)**3) == 0
height = r - (r*r-d*d/2)/r
assert simplify(2*pi*r*height-pi*d*d) == 0
# A normalized radial mollifier on a ball for the leading transverse coefficient.
# Use a polynomial cutoff here to allow exact disk and axial integration.
w = (1-r*r)**3
c = 1/integrate(4*pi*r*r*w,(r,0,1))
Y = c*integrate((1-r*r-z*z)**3,(z,-sqrt(1-r*r),sqrt(1-r*r)))
assert simplify(integrate(2*pi*r*Y,(r,0,1))-1) == 0
J = integrate(2*pi*r*Y**2,(r,0,1))
assert simplify(J-81/(32*pi)) == 0
assert simplify(integrate(2*pi*r*Y.subs(r,r/b)**2/b**4,(r,0,b))-J/b**2) == 0
# Flux in a complete cross section and the two regimes of cap subtraction.
Qcap = integrate(2*pi*r*Y,(r,0,t))
assert simplify(Qcap.subs(t,1)-1) == 0
assert limit(Qcap/t**2, t, 0) == Q(9,2)
# A shift by minus the whole projected charge vanishes on the larger exterior.
P,U = symbols("P U")
reading=P+U*Qcap
assert simplify(reading.subs({t:1,U:-P})) == 0
assert limit(reading,t,0) == P
beta,near,far = Q(2,3),Q(5,6),Q(1,2)
assert 0 < far < beta < near < 1
# Divide the two comparison errors by L/B^2 with B=L/log(L)^beta.
assert limit(t**(-beta), t, oo) == 0
assert limit((1+L/t**2)*t/L, L, oo) == 1/t
print("Photon dressing: signed shift, mass scale and sharp area cost passed.")
