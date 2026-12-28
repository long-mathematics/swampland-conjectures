"""Independent constants for a freely dispersing flux and two-probe observation."""
from fractions import Fraction as F
from math import pi, atan, sqrt, sin, cos
import sympy as S


def uniform_ball():
    # Unit radius. Use s=sqrt(1-r**2) so that r dr=-s ds.
    s, r = S.symbols("s r", positive=True)
    density = 3/(4*S.pi)
    a = 2*S.pi*S.integrate(s*(2*s*density)**2, (s, 0, 1))
    c = 2*S.pi*S.integrate(s*density**2*(2*s)**3/3, (s, 0, 1))
    # D as energy of the radial Coulomb field times area.
    d = (S.integrate(r**4, (r, 0, 1))+S.integrate(r**(-2), (r, 1, S.oo)))/(4*S.pi)
    assert (a, c, d) == (9/(8*S.pi), 3/(5*S.pi), 3/(10*S.pi))
    print("Unit ball A, C and D", a, c, d)


def projection():
    # C^1 radial compact profile proportional to (1-r**2)^2 inside the ball.
    # At x=(rho,0,z) the Coulomb field of a radial ball is given by Gauss.
    # Compare an interior cross integral with the full radial self-energy.
    import mpmath as m
    m.mp.dps = 28
    t = S.Symbol("t", positive=True)
    norm = 105/(32*S.pi)
    radial = 4*S.pi*norm*t**2*(1-t*t)**2
    assert S.integrate(radial, (t, 0, 1)) == 1
    enc = S.integrate(radial, (t, 0, t))
    d = (S.integrate(S.cancel((enc/t)**2), (t, 0, 1))+1)/(4*S.pi)
    # The constant C is evaluated independently using opposite longitudinal cuts.
    h = norm*t**5*S.Rational(16, 15)
    a = 2*S.pi*S.integrate(t*h*h, (t, 0, 1))
    x = S.Symbol("x")
    q = S.integrate(norm*(t*t-x*x)**2, (x, -t, x))
    c = 4*S.pi*S.integrate(t*S.integrate(q*(h-q), (x, -t, t)), (t, 0, 1))
    # In the overlap with the string, the potential is locally a polynomial.
    # Integrate B_in dot B_out directly, without projecting or integrating by parts.
    # For ONE end, split -t<z<t (r^2=1-t^2+z^2) and t<z<H+t.
    z = S.Symbol("z", real=True)
    R2 = 1-t**2+z**2
    ff = S.cancel(enc/t**3).subs(t**2, R2)
    center = S.integrate(q.subs(x, z)*ff*z, (z, -t, t))
    # Outer z integral of z/(rho^2+z^2)^(3/2) with the truncated line.
    # Write the end taper by averaging the upper limit H+w over a cross section.
    end = S.integrate(t*(center+h), (t, 0, 1))
    # The last integral is the exterior potential on-axis of a radial unit ball.
    assert S.simplify(end-2*d) == 0
    numerical = m.quad(lambda rr: 2*m.pi*105/(32*m.pi)*rr**2*(1-rr**2)**2*
                       m.quad(lambda mu: 1/m.sqrt(5**2+rr**2+10*rr*mu), [-1, 1]),
                       [0, 1])
    assert abs(numerical-m.mpf(1)/5) < 1e-24
    assert S.simplify(a*5-c-2*d+1/(10*S.pi)) > 0
    print("Radial profile A, C and D", a, c, d, "and cross term checked")


def paths():
    # Quarter chords for opening fraction b. The smallest spacelike margin
    # to the core is at either endpoint, even though the chord bends inward.
    v = .9
    for b in (1, .99, .8, .2):
        alpha = pi*b/4
        T = sin(alpha)/v
        for j in range(101):
            t = T*j/100
            assert sqrt(cos(alpha)**2+v*v*t*t)-t >= 1-T-1e-14
    assert F(1, 2) < (F(9, 10)*F(4, 5))**2
    # Unit square inradius L, meridian radius sqrt(2). Compare direct solid angle.
    for d in (3, 12, 40):
        N = 240
        w = 4*sum(d/(d*d+((i+.5)/N)**2+((j+.5)/N)**2)**1.5
                  for i in range(N) for j in range(N))/(N*N)
        assert abs(w-4*atan(1/(d*sqrt(d*d+2)))) < 2e-7
        assert w <= 4/(d*d)
    print("Cone chord margins and projected flux through the square checked.")


if __name__ == "__main__":
    uniform_ball()
    projection()
    paths()
