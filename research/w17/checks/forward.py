"""Crossing to all forward angular annuli and testing the critical L2 estimate."""
import sympy as sp
import mpmath as mp

r, b, s, d, v, t = sp.symbols("r b s d v t", positive=True)
D = 1/b-(sp.Rational(3, 2)-b/2)
assert sp.factor(D-(1-b)*(2-b)/(2*b)) == 0
C = 1/b-t*D/2
assert sp.simplify(C.diff(b)-(t-2)/(2*b*b)+t/4) == 0
# Solve for the elastic transfer divided by M^2. Use the stable root.
z = 2*r**2/(r+1/b+sp.sqrt((r+1/b)**2+D*r**2/2))
c = C.subs(t, -s/4)
assert sp.cancel((s*(r+c)-r**2).subs(s, z)) == 0
assert sp.limit(z/r**2, r, 0) == b
u = (1+r)*z/r**2
assert sp.limit(u.diff(b), r, 0) == 1
assert sp.limit(r*z.diff(r)/z, r, 0) == 2
x = (sp.sqrt(1+z/4)-1)/(sp.sqrt(1+z/4)+1)
assert sp.limit(x**2/(b**2*r**4), r, 0) == sp.Rational(1, 256)

# Project 1/b off the two nuisance functions.
def weighted(g, h):
    return sp.integrate(g*h*b*(1-b), (b, d, sp.Rational(1, 2)))


basis = [sp.Integer(1), b]
A = sp.Matrix([[weighted(g, h) for g in basis] for h in basis])
a = sp.Matrix([weighted(1/b, h) for h in basis])
assert A.subs(d, 0).is_positive_definite
norm = weighted(1/b, 1/b)
assert sp.simplify(norm-sp.log(1/(2*d))+sp.Rational(1, 2)-d) == 0
cost = (a.T*A.inv()*a)[0]
loss = cost.subs(d, 0)
assert loss.is_rational and loss > 0
assert sp.integrate(b*(1-b)*sp.log(b)**2, (b, 0, 1)) == sp.Rational(19, 108)
assert sp.integrate((1-b)/b, (b, 0, 1)) == sp.oo
mp.mp.dps = 48
G = sp.lambdify(d, A, 'mpmath')
p = sp.lambdify(d, a, 'mpmath')
previous = 0
for j in [4, 8, 16, 24]:
    delta = mp.mpf(2)**(-j)
    w = mp.lu_solve(G(delta), p(delta))
    f = lambda t: 1/t-w[0]-t*w[1]
    def integ(func):
        return mp.quad(lambda q: func(mp.exp(q))*mp.exp(2*q)*(1-mp.exp(q)),
                       [mp.log(delta), mp.log(mp.mpf(1)/2)])
    assert abs(integ(f))+abs(integ(lambda t: t*f(t))) < mp.mpf("1e-39")
    val = integ(lambda t: f(t)**2)
    predicted = (j-1)*mp.log(2)-mp.mpf(1)/2+delta-(p(delta).T*w)[0]
    assert mp.almosteq(val, predicted, abs_eps=mp.mpf("1e-39"))
    assert val > previous
    previous = val

# Numerical full Jacobian check at the shrinking support of the energy weight.
for e in [mp.mpf('0.0001'), mp.mpf('0.2'), mp.mpf('0.5')]:
    for rr in [mp.mpf('0.4'), mp.mpf('0.01'), mp.mpf('0.000001')]:
        disp = 1/e-mp.mpf('1.5')+e/2
        rho = 2*rr**2/(rr+1/e+mp.sqrt((rr+1/e)**2+disp*rr**2/2))
        slope = (2*rr-rho)/(rr+1/e+disp*rho/4)
        assert slope > 0
        assert 0 < (1+rr)*rho/rr**2 < 1
        assert mp.almosteq((rr+1/e)*rho+disp*rho**2/8, rr**2)
        assert abs(rr*slope/rho-2) <= 2*rr
print("Moving production angles, soft Jacobian, Gram subtraction and angular norms passed")
