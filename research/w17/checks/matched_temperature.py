"""Cutoff threshold certificate and independently matched static shell pairs."""
from fractions import Fraction as F

import mpmath as mp

from dilaton_neck import time, critical, critical_check, time_bounds, neck
from thermal_probe import propagate, close


def certificate():
    critical_check(4, ".05774889478", "1.0309375377")
    a, s, tau = F(3, 4), F(13, 2), F(5, 2)
    l, r = F(".05774889478"), F(".05774889479")
    # At the crossing, v0=v. v0 is decreasing by its defining integral
    # in the variable shifted by h.
    v, w = time_bounds(r, 1, 1)[0], time_bounds(l, 1, 1)[1]
    x, y = a+15*l*l, a+15*r*r
    assert l < r and 0 < v < w and r*w < 1 and 4*a/y > r*w
    assert v > 4*r/x and a > r*r
    # Bounds for -v', -v0' and their difference z0'.
    f = (4*a/y-r*w)/(a-l*l)
    g = (4*a/x-l*v)/(a-r*r)
    f0 = (1-r*w)/(1-l*l)
    g0 = (1-l*v)/(1-r*r)
    zl, zr = f-g0, g-f0
    # -log(T)'=15h/Z+tau*a*(v-4h/Z)/(a-h*h).
    bl = 1/r+(15*l/y+tau*a*(v-4*r/x)/(a-l*l))/s
    br = 1/l+(15*r/x+tau*a*(w-4*l/y)/(a-r*r))/s
    assert 0 < zl < zr and 0 < bl < br
    ml = 1+(1-r*r)*((1+1/s)*zl/br)**2
    mr = 1+(1-l*l)*((1+1/s)*zr/bl)**2
    assert F("1.03222797")**2 < ml < mr < F("1.03222799")**2
    print("D=6 matched cutoff threshold in (1.03222797, 1.03222799)")


def direct(h, eps, mu):
    # Dimensionful check in units beta=G=1, lambda_total=p.
    d, p, D = 4, 3, 6
    a = mp.mpf(".75")
    v = time(h, d, a)
    b = (1-(mu**2-1)*eps/2)/mu
    y = (mp.acos(h)-mp.acos(b))/mp.sqrt(1-h*h)
    assert 0 < y < v
    g, b0 = propagate(h, y, 1, h)
    close(b, b0)
    z, E = propagate(h, v-y, g, b+mu*eps)
    assert z > 0
    L = 1+eps
    close(E*E+(1-h*h)*z*z, L*L)
    N = z**a*mp.exp(-(1-a)*h*v)
    Z = a+(d*d-1)*h*h
    R = (mp.sqrt(Z)*z/(L*N))**(mp.mpf(1)/p)
    chi = N**D/R**2
    S = N*R**d
    A = (E+(d-a)/a*h*z)/L
    return chi, S, A


def main():
    certificate()
    mp.mp.dps = 62
    mu = mp.mpf("1.031")
    hc = critical(4, mp.mpf(".75"))
    for t in ["1e-5", "1e-6", "1e-9"]:
        h = hc+mp.mpf(t)
        chi, S, A = direct(h, 0, mu)
        z, E, _, I = neck(h, 4, mp.mpf(".75"))
        close(I, A)
        assert h < 1/mu < E
        V = E+z*mp.sqrt((mu*mu-1)*(1-h*h))
        assert V > A > 1
        for e in ["1e-7", "1e-8", "1e-10"]:
            eps = mp.mpf(e)
            # Initial estimate includes the displacement of the zero of z.
            dz = mp.diff(lambda u: neck(u, 4, mp.mpf(".75"))[0], hc)
            dh = mp.sqrt((mu**2-1)/(1-hc*hc))/dz
            hp = mp.findroot(lambda u: mp.log(direct(u, eps, mu)[0]/chi),
                             h+eps*dh, solver="newton")
            cp, Sp, Ap = direct(hp, eps, mu)
            close(cp/chi, 1)
            assert Sp < S and Ap < A and hp > h
        print("h-hc", t, "minimum probe margin", mp.nstr(V-A, 7),
              "matched action gain for the last pair", mp.nstr(A-Ap, 7))


if __name__ == "__main__":
    main()
