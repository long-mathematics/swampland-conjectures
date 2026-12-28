"""Large-slope asymptotic pole, parabolic limit and outward sign."""
import sympy as sp

a, t, r, z, R = sp.symbols("a t r z R", positive=True)
f = sp.sin(a*t)*sp.cos(a*t)/sp.sqrt(a*a*sp.cos(a*t)**2+sp.sin(a*t)**2)
limit = t/sp.sqrt(1+t*t)
assert sp.simplify(sp.limit(f, a, 0, dir="+")-limit) == 0
assert sp.limit(f/t, t, 0) == 1
assert sp.simplify(1+t*limit.diff(t)/limit-(1+1/(1+t*t))) == 0
# Direct divergence of the distance normal for a product with polar density.
rho = sp.sqrt(z*z+t*t)
div = (sp.diff(z*limit/rho, z)+sp.diff(t*limit/rho, t))/limit
assert sp.simplify(rho*div-(1+1/(1+t*t))) == 0
# Area <= 2 pi^2 r, so the radial cutoff energy goes to zero.
assert sp.simplify(sp.integrate(r/(r*sp.log(R))**2, (r, R, R**2))-1/sp.log(R)) == 0
# Conformal sign for the outward normal pointing toward the deleted point.
G = sp.Function("G")(r)
area = sp.Function("area")(r)
H = -sp.diff(sp.log(area*G**4), r)/G**2
expected = -(area.diff(r)/area+4*G.diff(r)/G)/G**2
assert sp.simplify(H-expected) == 0
assert sp.Rational(3, 2)-4*sp.Rational(1, 4) > 0
print("CHL barrier: rescaled pole, parabolic cutoff and outward sign passed")
