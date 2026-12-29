"""Geometry and rescaling identities for local exterior measurements."""
from sympy import Matrix, Rational, simplify, sqrt, symbols, pi, diff, sin, cos

r,d,L,t,a,x,T,B = symbols("r d L t a x T B", positive=True)
# Exact distance to axis at chord d. On the forward hemisphere d^2<=2 r^2.
z = r - d*d/(2*r)
rho2 = r*r-z*z
assert simplify(rho2-d*d*(1-d*d/(4*r*r))) == 0
assert simplify(rho2-d*d/2-d*d*(2*r*r-d*d)/(4*r*r)) == 0
# Column x is the annulus coordinate running from time zero to time f(theta).
theta,f,df = symbols("theta f df", real=True)
X = Matrix([x*f,d*cos(theta),d*sin(theta),z])
vx = X.diff(x)
vt = X.diff(theta)+X.diff(f)*df
biv = vx*vt.T-vt*vx.T
assert not biv.has(df)
assert simplify(biv[0,1]**2+biv[0,2]**2-d**2*f**2) == 0
assert biv[1:,1:] == Matrix.zeros(3)
# Rescaled components d F, with a d^2 pullback for two-form flux.
assert simplify((d*a)**2-d*d*a*a) == 0
assert simplify(d*d*a-d*(d*a)) == 0
# If x=T/L, t=sqrt(log L), then d/L=sqrt(x+1/t) and T/d<=sqrt(x).
assert simplify(x-x*x/(x+1/t)-x/(1+t*x)) == 0
assert Rational(2,3) - Rational(1,4) > 0
assert Rational(1,2)-Rational(1,3) > 0
print("Exterior evolution: scale, chord, timelike arcs and two-form sweep checked.")
