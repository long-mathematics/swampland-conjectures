"""Electric dilaton neck. Algebra, rational enclosures and numerical first law."""
from fractions import Fraction as F
from math import isqrt

import mpmath as mp
from sympy import symbols, factor, sqrt, diff


def root(x):
    """Rational enclosure by squaring integers."""
    scale = 10**24
    y = isqrt(x.numerator * scale**2 // x.denominator)
    a, b = F(y, scale), F(y + 1, scale)
    assert a*a <= x < b*b
    return a, b


def atan_small(x):
    assert 0 < x < F(1, 2)
    s = sum((-1)**i * x**(2*i+1)/(2*i+1) for i in range(26))
    return s, s + x**53/53


def atan_bounds(x):
    lo, hi = root(1+x*x)
    return 2*atan_small(x/(1+hi))[0], 2*atan_small(x/(1+lo))[1]


def time_bounds(h, d, alpha):
    # Machin's identity. Use the complementary angle in the trigonometric range.
    a, b = atan_small(F(1, 5))
    c, e = atan_small(F(1, 239))
    u, v = root(alpha-h*h)
    lo = atan_bounds(d*h/v)[0]
    hi = atan_bounds(d*h/u)[1]
    return (8*a-2*e-hi)/v, (8*b-2*c-lo)/u


def critical_check(d, hc, mu):
    alpha = F(d-1, d)
    h0, h1 = F(hc), F(hc)+F(1, 10**11)
    k = (d-alpha)/alpha
    m0, m1 = F(mu), F(mu)+F(1, 10**10)
    assert time_bounds(h0, d, alpha)[0] > time_bounds(h0, 1, 1)[1]
    assert time_bounds(h1, d, alpha)[1] < time_bounds(h1, 1, 1)[0]
    assert (1+k)*h1**2 < 1
    assert m0**2 < 1 + k*k*h0*h0/(1-h0*h0)
    assert m1**2 > 1 + k*k*h1*h1/(1-h1*h1)
    print("D =", d+2, "critical h in", float(h0), float(h1),
          "probe threshold in", float(m0), float(m1))


def algebra():
    a, d, x, h, J, k, z, lam, t = symbols("a d x h J k z lam t", positive=True)
    p = d-1
    c = a*a+2*p/d
    alpha = 2*p/(d*c)
    up = alpha*x-J
    phip = -2*a*x/c-2*J/a
    assert factor(up-a*phip/2-x) == 0
    # Here x = X', x^2-k = lambda^2/H^2.
    constraint = d*up**2/p+phip**2/2-2*(x*x-k)/c
    assert factor(constraint*p/d-alpha*k-J**2/(1-alpha)) == 0
    P = lam*z*h
    assert factor(phip.subs({x: -P, J: (1-alpha)*P})) == 0
    Z = alpha+(d*d-1)*h*h
    C = (lam*z)**2*(h*h-alpha)/p**2
    assert factor((d*P/p)**2-C-(lam*z/p)**2*Z) == 0
    assert factor((1-alpha)*(1+2*p/(d*a*a))-1) == 0
    # Derivative at contact in the matched-integral comparison.
    A = symbols("alpha", positive=True)
    D = d*d-1+t*t
    T = D+A*(1-t*t)
    V = sqrt(D)/sqrt(T)
    assert factor((V**2+x*(1-V**2))/(D+A*x*(1-t*t))-1/T) == 0
    assert factor(diff(V, t)*sqrt(T)-A*d*d*t/(sqrt(D)*T)) == 0
    # Response under changing Q at fixed volume.
    E = symbols("E", positive=True)
    action = E+(d-A)/A*h*z
    slope = p/A*h*z
    assert factor(action-d/p*slope-(E-h*z)) == 0
    assert factor(slope-p/(d-A)*(action-1)-p/(d-A)*(1-E)) == 0


def time(h, d, alpha):
    k = h*h-alpha
    if k == 0:
        return 1/(d*h)
    if k < 0:
        return mp.atan2(mp.sqrt(-k), d*h)/mp.sqrt(-k)
    return mp.atanh(mp.sqrt(k)/(d*h))/mp.sqrt(k)


def cs(h, y):
    if h == 1:
        return 1, y
    if h < 1:
        w = mp.sqrt(1-h*h)
        return mp.cos(w*y), mp.sin(w*y)/w
    w = mp.sqrt(h*h-1)
    return mp.cosh(w*y), mp.sinh(w*y)/w


def neck(h, d, alpha):
    p = d-1
    v = time(h, d, alpha)
    c, s = cs(h, v)
    z = c-h*s
    E = h*c-(h*h-1)*s
    Z = alpha+(d*d-1)*h*h
    log_area = (d*mp.log(Z)/2+(d-alpha)*mp.log(z)+(1-alpha)*h*v)/p
    action = E+(d-alpha)/alpha*h*z
    return z, E, log_area, action


def critical(d, a):
    return mp.findroot(lambda x: time(x, d, a)-time(x, 1, 1),
                       (0, 1/mp.sqrt(d*d-1)), solver="bisect", maxsteps=260)


def samples():
    mp.mp.dps = 52
    n = 0
    for d in [2, 3, 4, 8, 19]:
        for a in [mp.mpf(".01"), mp.mpf(d-1)/d, mp.mpf(".999")]:
            root_h = critical(d, a)
            prev = 0
            for h in sorted([root_h + mp.mpf("1e-7"), root_h*1.1, root_h*2,
                             mp.mpf(".99"), mp.mpf("1.01"), mp.mpf(9), mp.mpf(78)]):
                z, E, A, I = neck(h, d, a)
                assert 0 < z < (d-1)*h/mp.sqrt(1+(d*d-1)*h*h)
                assert abs(E**2-1-(h*h-1)*z*z) < mp.mpf("1e-42")
                assert z > prev
                prev = z
                assert d*(1-a)*h*z < a*(I-1) < d*h*z
                A1, I1 = [mp.diff(lambda t: neck(t, d, a)[j], h) for j in [2, 3]]
                assert A1 > 0
                assert abs(I1/A1-(d-1)*h*z/a) < mp.mpf("1e-37")
                n += 1
    print(n, "neck, action and tension samples passed.")


if __name__ == "__main__":
    algebra()
    critical_check(2, ".26967778993", "1.3060896548")
    critical_check(3, ".10771869639", "1.0694902080")
    critical_check(4, ".05774889478", "1.0309375377")
    critical_check(8, ".01338522298", "1.0059233627")
    samples()
