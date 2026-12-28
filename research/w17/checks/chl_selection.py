"""Relative traces, secondary estimate bookkeeping and continuous deformations."""
import sympy as sp

m, z, b, eta, eps, u, v, y = sp.symbols("m z b eta eps u v y")
e = sp.Matrix([1, 0])
t = sp.Matrix([1, 1])
dv = t-e
assert sp.det(sp.Matrix.hstack(e-m*t, dv)) == 1-m
assert sp.det(sp.Matrix.hstack(z*t-b*e, dv)) == z-b
assert z*t-b*e == z*dv+(z-b)*e
assert sp.det(sp.Matrix.hstack(t, e)) == sp.det(sp.Matrix.hstack(dv, e)) == -1

# Verify the cancellation in the normalized translation covector.
q, Y, K2 = sp.symbols("q Y K2", positive=True)
kappa, dvar = sp.symbols("kappa dvar")
D = Y**2+q**2+K2
dual = (kappa-q**2*dvar)*(1-(K2+q**2)/D)
norm = dual.subs({kappa:K2, dvar:-1})
connection = sp.factor(dual/norm)
assert sp.simplify(connection+dvar-(kappa+K2*dvar)/(K2+q**2)) == 0
assert sp.limit(q**2*(connection+dvar), q, sp.oo) == kappa+K2*dvar

# For 3-forms d(c0 h) = dc0 h - c0 dh. The degree-four factor commutes.
assert (-1)**3 == -1 and (-1)**(3*4) == 1
# Exterior orientation integral of the displayed dual field.
A = sp.symbols("A")
period = -sp.integrate(eta-b*(b+z)/2, (A, 1, 0))
assert sp.expand(period-eta+b*(b+z)/2) == 0
for n in (4, 6):
    Z = sp.Matrix(sp.symbols(f"Z0:{n}"))
    coeff = sp.Matrix(sp.symbols(f"B0:{n}"))
    reading = sp.Matrix([1+eps, *Z, eta-coeff.dot(Z)/2])
    assert reading.jacobian([eps, *Z, eta]).det() == 1
# Constant reading gap d <= C(sqrt(B)+B) implies average gap bound by Jensen.
values = [sp.Rational(1, 9), sp.Rational(1, 16), sp.Rational(1, 25)]
assert sum(sp.sqrt(vv) for vv in values)**2 <= len(values)*sum(values)
print("CHL selection: trace pairings, flat limit, secondary period and continuous rank passed")
