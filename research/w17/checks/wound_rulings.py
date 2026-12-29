"""Primitive directions, two movable strips and coincident projected cylinders."""
from itertools import product
from math import gcd, pi, sin, sqrt
import sympy as s


for a, b in product(range(8), repeat=2):
    if gcd(a, b, 8) != 1:
        continue
    # At most two forbidden directions, from rho and the derivative kernel.
    directions = [(1, 8*n) if a % 2 else (8*n, 1) for n in range(3)]
    assert all(gcd(i, j) == gcd(a*i+b*j, 8) == 1 for i, j in directions)
    assert all(i*l != j*k for i, j in directions for k, l in directions
               if (i, j) != (k, l))

f, g, r = s.symbols("f g r")


def densities(t):
    return t, s.Rational(1, 16)-(1+2*r)*t


assert s.expand(s.Matrix([densities(f), densities(g)]).det()) == (f-g)/16
# A concrete elliptic model with f(s)=sin(s) and flat speed density.
delta, shift = .04, sqrt(2)/5
assert 3*delta < min(shift, 1-shift)
for a, b in product((-.004, 0, .004), repeat=2):
    # Two nonnegative perturbations 1 +/- sin(s) preserve a strict gap.
    assert delta-2*(abs(a)+abs(b)) > 0
    assert delta+2*(abs(a)+abs(b)) < shift
    sep = [delta+a*(1+sin(2*pi*k/128))+b*(1-sin(2*pi*k/128))
           for k in range(128)]
    assert 0 < min(sep) <= max(sep) < shift

I = 6.
for length in (1.5, 3., 4., 5.5):
    eps = sqrt(1-(length**2/(2*pi*I))**2)
    n = 4096
    energy = sum((length/(2*pi))**2/(1+eps*sin(2*pi*k/n))
                 for k in range(n))*2*pi/n
    assert abs(energy-I) < 1e-10

# dF wedge du evaluates to zero on meridian x rotation for any F(u,r).
R, t, u, dR, du, Fr, Fu = s.symbols("R t u dR du Fr Fu", real=True)
radial = s.Matrix([s.cos(t), s.sin(t), 0])
axis = s.Matrix([0, 0, 1])
grad = Fr*radial+Fu*axis
angular = R*radial.diff(t)
meridian = du*axis+dR*radial
assert s.simplify(grad.dot(meridian)*axis.dot(angular)
                  -grad.dot(angular)*axis.dot(meridian)) == 0
print("Order-eight slopes, strip variation, speed and axial-current checks passed.")
