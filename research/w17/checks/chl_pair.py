"""Exact north collar, cap seam, mass interval and fixed-scale checks."""
import sympy as sp

R, lam, Y, a, f, w, D = sp.symbols("R lam Y a f w D", positive=True)
dot, chi, dR, dtau, du, dv = sp.symbols("dot chi dR dtau du dv", real=True)
q2 = lam**2-R**2
dq2 = (lam*dot*dtau-R*dR)**2/q2
# Terms due to the new longitudinal variable. Match identically on BOTH ends.
out2 = w**2*(dtau**2+(dR-dot*R*dtau/lam)**2/(1-R**2/lam**2))
inn2 = dR**2+dq2+(1-dot**2)*dtau**2
for side in (-1, 1):
    assert sp.factor((out2-inn2).subs({w:1, dot:side})) == 0
assert sp.factor(inn2.subs(dR, 0)-(1+dot**2*R**2/q2)*dtau**2) == 0

# Angular coefficients on the linear part and on the nonlinear end overlap.
F2 = w**2*f**2*q2/(f**2+q2)
A = 1-chi*f**2/(f**2+q2)
mu2 = Y**2*(1-chi*Y**2/(Y**2+w**2*(f**2+q2)))
Lambda = a**2*R**2/lam**2+q2/lam**2
u4 = w**2*lam**2
assert sp.factor(F2.subs(f, a*R)-u4*a**2*R**2*q2/(lam**4*Lambda)) == 0
assert sp.factor(A.subs(f, a*R)-(1-chi+chi*q2/(lam**2*Lambda))) == 0
assert sp.factor(mu2.subs(f, a*R)-Y**2*(1-chi*Y**2/(Y**2+u4*Lambda))) == 0
angular = F2*(du+dv)**2+mu2*(du-A*(du+dv))**2
end = f**2*du**2+q2*dv**2-(f**2*du-q2*dv)**2/(Y**2+f**2+q2)
assert sp.factor(angular.subs({w:1, chi:1})-end) == 0
assert sp.factor(sp.limit(angular.subs(w, 1), lam, sp.oo)-f**2*(du+dv)**2-Y**2*dv**2) == 0
assert sp.factor(sp.limit(end, lam, sp.oo)-f**2*(du+dv)**2-Y**2*dv**2) == 0

# Polar map for the mass formula, width pi/2. The positive cone term includes
# the entire oriented interval, even when s ranges over negative values.
s, theta = sp.symbols("s theta", real=True)
den = sp.cosh(2*s)+sp.cos(2*theta)
z = -sp.sinh(2*s)/den
rho = sp.sin(2*theta)/den
ratio = rho**2/(rho.diff(s)**2+z.diff(s)**2)
numer = sp.together(ratio-sp.sin(2*theta)**2/4).as_numer_denom()[0]
assert sp.factor(numer.subs({sp.sin(2*theta)**2:1-sp.cos(2*theta)**2,
                             sp.sinh(2*s)**2:sp.cosh(2*s)**2-1})) == 0
axis = sp.trigsimp(z.subs(theta, 0))
assert sp.limit(axis, s, -sp.oo)-sp.limit(axis, s, sp.oo) == 2
b, L, T = sp.symbols("b L T", positive=True)
S = sp.log(L*b**2/T)
assert sp.simplify(sp.integrate(L*b**2*sp.exp(-s), (s, S, sp.oo))-T) == 0
assert sp.simplify(sp.integrate(sp.exp(s)/(L*b**2), (s, 0, S))-(1/T-1/(L*b**2))) == 0
# Curvature contribution after multiplying by the flat meridian conformal factor.
F, G, deriv = sp.symbols("F G deriv", positive=True)
exp_alpha = rho/(F*deriv)
exp_U = rho/(G**2*F)
assert sp.simplify((G**-4)*(exp_alpha/exp_U)**2-1/deriv**2) == 0
print("CHL pair: both seam signs, angular and axial limits, mass map and bounded length errors passed")
