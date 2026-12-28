"""Scalar constraint identities, the first variation and tension normalization."""
import sympy as s
t, x = s.symbols('theta s', real=True)
eps = s.symbols('epsilon', positive=True)
alpha = 1-eps
v = s.cosh(x)+s.cos(t)
G = (2*v)**(-s.Rational(1, 2))

def zero(expr):
    z = s.trigsimp(s.simplify(expr*v**3))
    assert z == 0, z

zero(-G.diff(x, 2)-G.diff(t, 2)-s.cot(t)*G.diff(t)+G/4)
zero(G.diff(x)**2+G.diff(t)**2-(G**2).diff(t, 2)/4
     +s.diff(s.sinh(x)/v**2, x)/8)
# Substitute y=tanh(s/2) at the north pole.
y = s.Symbol('y')
mass_integral = s.integrate((1-y**2)/4*2/(1-y**2), (y, -1, 1))
assert mass_integral == 1
print("regular coefficient derivative", mass_integral/8)
# R_base/2=-D_ss/D, then subtract the circle warping term (Delta_base f)/f.
D = s.Function('D')(x, t)
f = alpha*s.sin(t)
scalar_half = -D.diff(x, 2)/D - (f.diff(t)/D).diff(t)/(f*D)
density = alpha*D.diff(t)/(D**3*f)
K = D**(-2)-D.diff(x, 2)/D+(f.diff(t)-alpha)*D.diff(t)/(D**3*f)
assert s.simplify(scalar_half-K-density) == 0
assert s.simplify(alpha*(1/alpha-1)-eps) == 0
print("smoothed regular curvature and integrated tension verified")

