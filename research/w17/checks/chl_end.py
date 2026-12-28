"""Check the CHL end by a direct scalar-curvature trace and bulk flux integration."""
import sympy as sp

Y, q, f, a, rho = sp.symbols("Y q f a rho", positive=True)
d, d2, theta = sp.symbols("d d2 theta", real=True)
D = Y**2+f**2+q**2
vertical = sp.Matrix([f**2, -q**2])
g = sp.diag(f**2, q**2)-vertical*vertical.T/D
assert sp.factor(g.det()-Y**2*f**2*q**2/D) == 0
# Transformation (dy,dphi) -> (du,dv).
change = sp.Matrix([[1, 0], [-1, 1]])
conn = sp.Matrix([1, -q**2/(f**2+q**2)])
decomp = Y**2*(f**2+q**2)/D*conn*conn.T+sp.diag(0, f**2*q**2/(f**2+q**2))
assert (change.T*g*change-decomp).applyfunc(sp.factor) == sp.zeros(2)

# Directly trace the shape operators in the two radial directions.
def dr(expr):
    return d*expr.diff(f)+d2*expr.diff(d)


def dq(expr):
    return expr.diff(q)


R = 0
for diff in (dr, dq):
    shape = (g.inv()*diff(g)/2).applyfunc(sp.factor)
    tr = sp.factor(shape.trace())
    R -= 2*diff(tr)+tr**2+(shape**2).trace()
prediction = -2*d2/f*(1-f**2/D) + 6/D*(d**2*(1-f**2/D)+1-q**2/D)
assert sp.factor(R-prediction) == 0

sn, cs = sp.sin(theta), sp.cos(theta)
lam = a**2*sn**2+cs**2
F = a*sn*cs/sp.sqrt(lam)
assert F.diff(theta).subs(theta, 0) == a
assert F.diff(theta).subs(theta, sp.pi/2) == -1
assert sp.trigsimp(sp.factor(F.diff(theta, 2)+F*(1+3*a*a/lam**2))) == 0
assert sp.trigsimp((f**2*q**2/(f**2+q**2)).subs({f:a*rho*sn, q:rho*cs})-rho**2*F**2) == 0

# Direct polar Jacobian for the bulk 8-form. The other four directions are K3.
phi, y, J = sp.symbols("phi y J", real=True)
jac = sp.Matrix([rho*cs, phi-y, rho*sn, y]).jacobian([rho, theta, phi, y])
assert sp.trigsimp(jac.det()) == -rho
# 1/2 F^2 = (J-1) dJ dv b d(alpha), J(0)=0 and J(infinity)=1.
# A large round link contains the J=1 plateau wherever d(alpha) is supported.
assert -sp.integrate(J-1, (J, 0, 1)) == sp.Rational(1, 2)
print("CHL end: quotient determinant, direct curvature, both axes and bulk Page sign passed")
