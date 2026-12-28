"""Eleven-dimensional CHL handle, including both axial boundary terms."""
import sympy as sp

a, R, c, u, Y, G, r, T, L = sp.symbols("a R c u Y G r T L", positive=True)
w, gamma, A, f, F, B, k = sp.symbols("w gamma A f F B k", positive=True)
theta, z, rho = sp.symbols("theta z rho", positive=True)
# Equalities for the angular, KK, exterior form and spectator blocks.
block = sp.Matrix([[u**4, 0, 0], [0, u**4*f**2+Y**2*A**2, -Y**2*A],
                   [0, -Y**2*A, Y**2]])
inverse = block.inv()
assert sp.simplify(block.det()-Y**2*u**8*f**2) == 0
# Squared norms of dtheta dphi and dtheta dphi dy.
assert sp.simplify(inverse[:2, :2].det()-u**(-8)/f**2) == 0
assert sp.simplify(inverse.det()-u**(-8)/(Y*f)**2) == 0
magnetic = {"theta", "phi", "X1", "X2"}
internal = {f"X{i}" for i in range(1, 5)}
seven = {"theta", "phi", "y"} | internal
spatial = seven | {"xi1", "xi2", "s"}
electric = spatial - seven
assert len(electric) == 3 and not (magnetic & electric)
extrinsic = sp.diag(k, -k, *([0]*8))
assert extrinsic.trace() == 0 and (extrinsic**2).trace() == 2*k**2

# Shape of the outer matching collar. Check the integrated derivative and tail.
cap = sp.Function("cap")(R-c)
eta = cap/(a*R)
assert sp.simplify(eta.diff(R, 2) + 2*eta.diff(R)/R-cap.diff(R, 2)/(a*R)) == 0
assert sp.simplify((a*R**2*eta.diff(R)).diff(R)-R*cap.diff(R, 2)) == 0
g2 = w**2*sp.Matrix([[1+gamma**2*R**2, -gamma*R], [-gamma*R, 1]])
assert sp.simplify(g2.inv()[1, 1] - (1+gamma**2*R**2)/w**2) == 0
v, h, edge = sp.symbols("v h edge", positive=True)
pos = edge-h/(1+h*v)
assert sp.simplify(pos.diff(v)-h**2/(1+h*v)**2) == 0
assert sp.simplify(-1/(edge-pos)+1/h+v) == 0

# Möbius map of the strip. pi*theta = pi-y, y=pi(1-theta).
x, y = sp.symbols("x y", real=True)
den = sp.cosh(x)-sp.cos(y)
zz, rr = -sp.pi/2*sp.sinh(x)/den, sp.pi/2*sp.sin(y)/den
norm2 = (zz.diff(x)**2+rr.diff(x)**2)*sp.pi**2
assert sp.trigsimp(sp.factor(rr**2-norm2*sp.sin(y)**2/sp.pi**2)) == 0
assert sp.trigsimp(sp.factor(zz.diff(x)-rr.diff(y))) == 0
assert sp.trigsimp(sp.factor(rr.diff(x)+zz.diff(y))) == 0
assert sp.limit(zz.subs(y, sp.pi), x, sp.oo) == -sp.pi/2
assert sp.limit(zz.subs(y, sp.pi), x, -sp.oo) == sp.pi/2
assert sp.limit(sp.sin(sp.pi*theta)/(sp.pi*a*theta), theta, 0) == 1/a

# Warped circle curvature from the 2-dimensional base and the fiber length.
U, al = (sp.Function(name)(rho, z) for name in ("U", "alpha"))
def lap(g):
    return g.diff(rho, 2)+g.diff(z, 2)
length = rho*sp.exp(-U)
warped = -2*lap(al-U)-2*lap(length)/length
expected = -2*lap(al)+4*(lap(U)+U.diff(rho)/rho)-2*(U.diff(z)**2+U.diff(rho)**2)
assert sp.simplify(warped-expected) == 0
D, Dir = sp.symbols("D Dir", real=True)
axis_integral = 2*sp.pi**2*sp.log(1/a)
normal_flux = 4*sp.pi*r**2*sp.diff(-2*D/r, r)
sol = sp.solve(-2*axis_integral+4*normal_flux-2*Dir, D)[0]
assert sp.simplify(2*sol-Dir/(8*sp.pi)-sp.pi/4*sp.log(1/a)) == 0
assert sp.simplify(sp.sqrt(L)*T**(-sp.Rational(3, 2))*sp.sqrt(T/L)-1/T) == 0
print("CHL handle: field weights, momenta, collar, strip map, curvature and mass passed")
