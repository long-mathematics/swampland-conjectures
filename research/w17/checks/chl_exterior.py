"""Radial rounding, breathing mode and null comparison in the fixed CHL exterior."""
import sympy as sp

r, A0, A1, B, M, D, rho, H = sp.symbols("r A0 A1 B M D rho H", positive=True)
# Check normalization of A0+A1/x in the isotropic radius r=A0^2 x.
x = r/A0**2
mass = 2*A0*A1
assert sp.factor((A0+A1/x)**4/A0**4-(1+mass/(2*r))**4) == 0
# A compact unit radial source j on a scale B gives exterior coefficients
# by its first and second moments. Use a polynomial with vanishing endpoints.
y = sp.symbols("y", real=True)
src = M/B**4*((y/B-1)*(4-y/B))**2/8
U = 1+D/r-sp.integrate((y-y*y/r)*src, (y, B, r))
assert sp.factor(U.diff(r, 2)+2*U.diff(r)/r+src.subs(y, r)) == 0
assert sp.simplify(U.subs(r, B)-1-D/B) == 0
assert sp.simplify(U.diff(r).subs(r, B)+D/B**2) == 0
for power in [1, 2]:
    moment = sp.factor(sp.integrate(y**power*src, (y, B, 4*B)))
    assert moment.is_positive and moment.as_powers_dict()[B] == power-3

# Base warp e^(2c sigma) and internal e^(2 sigma).
base, fiber = 4, 5
c = -sp.Rational(fiber, base-2)
assert (base-2)*c+fiber == 0
assert -(base-2)*c-fiber == 0  # external Hessian
assert (base-2)*c**2+fiber*(2*c-1) == -sp.Rational(35, 2)
assert -(base-2)*c**2-fiber*c == 0  # external trace gradient
assert sp.simplify(H**(sp.Rational(5, 2))*sp.exp(c*sp.log(H))) == 1
m, phi = (sp.Function(name)(r) for name in ("m", "phi"))
f = 1-2*m/r
# Areal radius has proper derivatives sqrt(f) and f'/2.
scalar = 2*(1-f)/r**2-2*f.diff(r)/r
assert sp.simplify(scalar-4*m.diff(r)/r**2) == 0
assert sp.simplify(scalar.subs(m.diff(r), f*r**2*phi.diff(r)**2/2)-2*f*phi.diff(r)**2) == 0

# Null improvement via exp(-x) >= 1-x, checked without floating point.
eps = sp.Rational(1, 100)
u, v = sp.symbols("u v", positive=True)
loss = 2*eps*v/(1-6*eps)*(1/(v/3)-1/v)
assert sp.simplify(loss-4*eps/(1-6*eps)) == 0
assert (1-loss)/2 > sp.Rational(1, 3)
# Smooth-data inequality in log radius for a concrete C^1 joining profile.
t = sp.symbols("t", real=True)
shape = 3*t**2-2*t**3
assert sp.factor(shape.diff(t)-sp.Rational(3, 2)+6*(t-sp.Rational(1, 2))**2) == 0
assert sp.Rational(35, 4)*(sp.Rational(3, 2)/32)**2 < 2*eps
print("CHL fixed exterior: radial moments, warp, Einstein constraint and null improvement passed")
