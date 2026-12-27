#!/usr/bin/env python3
"""Independent regressions of continuum formulas. Python 3.10+ and mpmath.
These are numerical checks, not verification of microscopic validity.
"""
from mpmath import mp

mp.dps = 40


def close(a,b):
    assert mp.almosteq(a,b,rel_eps=mp.mpf('1e-25'),abs_eps=mp.mpf('1e-25')), (a,b)


def contact():
    K = mp.gamma(mp.mpf(1)/4)**2/(4*mp.sqrt(mp.pi))
    for A,c in [(1,'0.3'), (2,'0.8'), (3,'0.999')]:
        c = mp.mpf(c)
        v = lambda r: c*A/mp.sqrt(r**4+(1-c**2)*A**2)
        # Radial integral of r^2 (sqrt((1+B^2)(1+v^2))-1).
        # Rationalize to avoid cancellation in the infinite tail.
        def density(r):
            w = v(r)**2
            return (A**2*(1+w)+r**4*w)/(mp.sqrt((r**4+A**2)*(1+w))+r*r)
        ell = mp.quad(v,[0,1,mp.inf])
        close(ell, K*mp.sqrt(A)*c/(1-c*c)**mp.mpf('0.25'))
        E = mp.quad(density,[0,1,mp.inf])
        close(E, A*c*ell + 2*K/3*A**mp.mpf('1.5')*(1-c*c)**mp.mpf('0.75'))
        print("DBI (A,c,ell,E/(4*pi*T6))", A,c,mp.nstr(ell,10),mp.nstr(E,10))


def loop():
    # The unperiodized term for a circular defect of any radius = -1/2
    # in units q^2/(2e^2), obtained without a separate field subtraction.
    for a in (1,2,5):
        def integrand(theta):
            t = -2*mp.sin(theta/2)**2
            return (2*mp.pi*a*a)*t/(4*mp.pi**2*(-2*t*a*a))
        close(mp.quad(integrand,[0,mp.pi,2*mp.pi]),-mp.mpf('0.5'))
    for r in (mp.mpf('0.25'),mp.mpf('2')):
        # Integrate the positive angular kernel on an entire plane.
        close(mp.quad(lambda t: 2*t*r*r/(r*r+t*t)**2,[0,r,mp.inf]),1)
        for h in (3,11):
            tail = mp.quad(lambda x:r**2/(r*r+x*x)**mp.mpf('1.5'),[h,mp.inf])
            close(tail,1-h/mp.sqrt(h*h+r*r))
    # Period-one Green function at separation 1/2 on the circle.
    for x in (1,3,7):
        direct = mp.nsum(lambda n:1/(x*x+(n+mp.mpf('0.5'))**2),[-mp.inf,mp.inf])
        close(direct/(4*mp.pi**2),mp.tanh(mp.pi*x)/(4*mp.pi*x))
    print("Circular loop, angular kernel, finite-strip tail and periodic Green checks passed")


def cap():
    # A C^1 test transition, chi'=(3/4)(1-t^2) on |t|<1.
    # Evaluate the angular far energy two ways, omitting its constant factor.
    dp = lambda t: mp.mpf(3)/4*(1-t*t)
    close(mp.quad(dp,[-1,1]),1)
    slope_cost = mp.quad(lambda t:(1+t*t)*dp(t)**2,[-1,1])
    close(slope_cost,mp.mpf(24)/35)
    for r in (2,7,23):
        radial = mp.quad(lambda x:dp(x/r)**2*(1+(x/r)**2)/r**3,[-r,r])
        close(radial,slope_cost/r**2)
    print("Bend flux and far energy checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    contact()
    loop()
    cap()
