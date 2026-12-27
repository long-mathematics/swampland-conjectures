"""Diagnostics for the W17 lens, aperture and stationary estimates.

Run with Python 3 and SciPy, assertions enabled. Nothing here assumes or
certifies a physical realization of the localized source.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import cos, exp, isclose, log, pi, sin, sqrt
from random import Random

from scipy.integrate import quad


def close(x, y):
    assert isclose(float(x), float(y), rel_tol=1.e-9, abs_tol=1.e-10), (x, y)


def lens():
    # Integers on the internal disk with triple boundary after subdivision.
    # Test also the end-face telescoping with opposite signs on a slab.
    rng = Random(1729)
    for k, doubling, width in product((-1, 1), (1, 2), (1, 3, 17, 46)):
        for _ in range(25):
            low, upper = [Q(rng.randint(-100, 100), 19) for _ in range(2)]
            flux = (upper-low-doubling*k)/3
            periods = [rng.randrange(-5, 6) for _ in range(width)]
            periods[-1] += (doubling*k-sum(periods)) % 3
            actual = flux + (doubling*k-sum(periods))//3
            assert (actual-flux) % 1 == 0
            jumps = [Q(rng.randint(-100, 100), 11) for _ in range(width-1)]
            values = [low]+jumps+[upper]
            sides = [y-x-n for x, y, n in zip(values, values[1:], periods)]
            assert sum(sides) == 3*actual
            assert sum(periods) % 3 in (1, 2) and any(periods)
    for dimension in (6, 7):
        # Face, codimension of test faces, dual critical exponent.
        f = dimension-3
        p = Q(f+1, f)
        assert f*(p-1)-1 == 0
        for h in (Q(1, 64), Q(1, 32), Q(1, 4)):
            for rho in (Q(1, 512), h, Q(1, 2)):
                cost = min(rho**3/h, rho**2)
                if rho <= h:
                    assert rho**dimension/h/rho**f == cost
                else:
                    assert rho**dimension/rho**(f+1) == cost
            # Unit normal flux on spheres of dimension f.
            direct = quad(lambda b: b**(-f), float(h), 1.)[0]
            close(direct, (h**(1-f)-1)/(f-1))
    print("cochains, interval signs, covering costs and cutoff powers passed")


def stress():
    # Each unordered curvature component on R^3 x T^4 separately.
    # Slot 0 is radial. tr_ext is the external stress trace.
    for i, j in combinations(range(7), 2):
        ext = int(i < 3)+int(j < 3)
        tr_ext = sum(1-2*int(k in (i, j)) for k in range(3))
        mixed, internal = int(ext == 1), int(ext == 0)
        jrad = int(i == 0)
        assert tr_ext == -1+2*mixed+4*internal
        assert 1-2*jrad+tr_ext <= 2*mixed*(1-jrad)+4*internal
        assert tr_ext-(1-2*jrad) <= 4*(mixed+internal)
    # Integrate the weighted scalar identity on a shell using a harmonic
    # scalar with l=1 regular and decaying parts, plus a radial monopole.
    # Angular averages: cos^2 = 1/3, sin^2 = 2/3.
    for a, b, c in ((0, 1, 0), (2, 1, -1), (1, -3, 4)):
        def left(r):
            x = (r-1)/2
            cutoff = (x*(1-x))**3
            g, dg = a*r+c/r**2, a-2*c/r**3
            # radial b/r cancels in d_r + 1/r.
            return r**3*cutoff*((dg+g/r)**2/3+2*(g/r)**2/3)

        def right(r):
            x = (r-1)/2
            f = x*(1-x)
            first = 1.5*f*f*(1-2*x)
            second = 1.5*f*((1-2*x)**2-f)
            u = .5*((b/r)**2+(a*r+c/r**2)**2/3)
            return r**2*u*(2*first+r*second)

        close(quad(left, 1, 3)[0], quad(right, 1, 3)[0])
    print("21 stress components, scalar radial cancellation and angular mode passed")


def aperture():
    # Check the northern return signal and zero total class in the
    # commuting example. The two lifted disk frames agree globally.
    for r, w, ratio in product((100, 300, 1000), (1, 3, 10), (2, 3, 20)):
        L = ratio*r
        for frac in (1, 1.25, 1.5, 1.75, 2):
            theta = w*frac/r
            x, rho = r*cos(theta), r*sin(theta)
            u = .5*(x/r-(x-L)/sqrt((x-L)**2+rho**2))
            assert 0 <= 1-u <= theta**2
            assert abs(sin(pi*u/3)) > .8
    # Exact width scaling of a C^1 cutoff and the full derivative
    # including the longitudinal component for an ideal unit return.
    for width, slope in product((.2, 1., 4., 21.), (0., .1, -.7)):
        def density(rho):
            q = rho/width
            dg = 6*(q-1)*(2-q)
            return 2*pi*dg**2*(1+q*q*slope*slope)/(width**2*rho)

        c1 = 36*(4*log(2)-Q(11, 4))
        c2 = Q(9, 5)
        close(quad(density, width, 2*width)[0], 2*pi*(c1+c2*slope**2)/width**2)
    for gamma in (0., .25, .5, .51, .75, .99):
        for n in (4., 20., 35.):
            exponent = 1-2*gamma
            direct = quad(lambda x: exp(x*exponent), 0., n)[0]
            close(direct, n if not exponent else (exp(n*exponent)-1)/exponent)
        K = 2+int(1/(1-gamma))
        # In t=sqrt(ab) units the lower power beats the upper power.
        assert (1+K)*(1-gamma) > 1
    print("band signal, mixed derivative, three rates and scale selection passed")


def fixed_stress():
    # Axial moment of the BPST cone. Check the angular integral both
    # in stereographic radius and after transformation to a beta law.
    def moment(b):
        def mean(v):
            return 6*v*(1-v)*(1-(1+b*b)*v)/(1+(b*b-1)*v)
        return quad(mean, 0., 1., epsabs=1.e-13, epsrel=1.e-13)[0]

    last = 1.
    for b in (.1, .25, .5, 1., 2., 4., 10.):
        def density(r):
            return 12*r**3*b**4/(b*b+r*r)**4

        def axial(r):
            return density(r)*(1-r*r)/(1+r*r)

        close(quad(density, 0., float('inf'))[0], 1)
        close(quad(axial, 0., float('inf'))[0], moment(b))
        close(moment(b), -moment(1/b))
        assert -1 < moment(b) < last
        last = moment(b)
    t = 1.e-5
    close((moment(1+t)-moment(1-t))/(2*t), -.8)
    assert abs((1-moment(.0001))/1.e-8-4) < 1.e-4
    print("fixed-plane cone force, inversion, slope and saturation passed")


if __name__ == "__main__":
    lens()
    stress()
    aperture()
    fixed_stress()
