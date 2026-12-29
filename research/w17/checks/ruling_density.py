"""Harmonic duals, tilted conifold planes and the marginal power."""
import sympy as s

r, h, a = s.symbols("r h a")
j = h+r*a


def integral(x):
    f = s.Poly(x, h, a)
    return 16*(f.coeff_monomial(h**3)+f.coeff_monomial(h*h*a))


eta = s.diff(j**2, r)/32
eta2 = j**2/16-(1+2*r)*eta
assert [(integral(q*h), integral(q*a)) for q in (eta, eta2)] == [(1, 0), (0, 1)]
assert integral(a*j**2) == 16
w, t, W, T, b, B = s.symbols("w t W T b B")
x, y, radius, u = s.symbols("x y radius u", positive=True)
Q = x*(t+b*w)*(T+B*W)+y*w*W
# Multiply each Hessian entry by Q^(4/3). Allow arbitrary complex shear b.
matrix = s.Matrix([[s.Rational(2, 3)*Q*s.diff(Q, z, Z)
                    - s.Rational(2, 9)*s.diff(Q, z)*s.diff(Q, Z)
                    for Z in (W, T)] for z in (w, t)])
assert s.expand(matrix.det()-s.Rational(8, 27)*x*y*Q**2) == 0
R = s.Rational
mass = 3*s.pi/x*((x*radius**2+y*u**2)**R(1, 3)-(y*u**2)**R(1, 3))
assert s.simplify(s.diff(mass, radius)-2*s.pi*radius*(x*radius**2+y*u**2)**R(-2, 3)) == 0
assert s.simplify(s.limit((mass-mass.subs(u, 0))/u**R(2, 3), u, 0, dir="+")
                  +3*s.pi*y**R(1, 3)/x) == 0
assert 4*R(2, 3)-4 == -R(4, 3)
print("Harmonic derivatives, tilted cone density and negative cusp passed.")
