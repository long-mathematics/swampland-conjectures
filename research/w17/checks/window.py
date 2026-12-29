"""Order-five charge and pair band, slit contour estimates and dispersive controls."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

import mpmath as mp

rho = (2, -2, 0, 4, -4)
m = (1, 1, 0, -1, -1)


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


# In five times charge coordinates the two finite tests are simple congruences.
def in_E(v):
    return sum(v) == 0 and any(
        len({(x-j*y) % 5 for x, y in zip(v, rho)}) == 1 for j in range(5))


def in_full(v):
    return sum(v) == 0 and dot(v, rho) % 5 == 0


def small_members(cut):
    r = isqrt(cut)
    for head in product(range(-r, r+1), repeat=4):
        v = head+(-sum(head),)
        if 0 < dot(v, v) <= cut:
            yield v


full = [v for v in small_members(10) if in_full(v)]
pert = [v for v in small_members(10) if in_E(v)]
assert m in full and m not in pert
assert all(v in full for v in pert)
assert min(dot(v, v) for v in full) == 4
assert min(dot(v, v) for v in pert) == 10
s0 = F(32, 25)
assert F(16, 5)/s0 == F(5, 2)
# Monotone bounds using 3.14 < pi < 22/7.
lo, hi = F(314, 1800), F(22, 126)
assert hi < F(1, 5)
assert lo/2-hi**3/24 > F(1, 12)
assert F(22, 7*12) < F(3, 10)
assert F(3, 4)/(F(5, 4)-F(3, 10)) < F(4, 5)
y = F(1, 32)
assert F(1, 12)/(1+y**2)-y/(1-y)**2 > F(1, 24)

mp.mp.dps = 36
a = mp.pi/18
assert 2/(1-mp.sin(a)) < mp.mpf('2.5')


def h(x):
    # Average of the conjugate pair of Poisson kernels on the arc.
    return mp.quad(lambda t: (1-x*x)/(1+x*x+2*x*mp.sin(t)), [0, a])/a


for i in range(1, 10):
    x = mp.mpf(i)/18
    assert h(x) <= 1-x/24
    assert h(-x/16) >= 1+x/(16*12)
    t = 4*x/(1+x)**2
    assert mp.almosteq(t/(1+mp.sqrt(1-t))**2, x)
    assert mp.almosteq(mp.diff(lambda r: mp.log(4*r/(1+r)**2), x),
                       mp.sqrt(1-t)/x)
# A continuous beta density tests the constants in the smooth control.
p = lambda u: 30*(u-1)**2*(2-u)**2
assert mp.almosteq(mp.quad(p, [1, 2]), 1)
s = mp.mpf(32)/25
for r in (5, 12, 25):
    delta = mp.exp(-r)
    form = lambda t: mp.quad(lambda u: p(u)*delta*u/(delta*u-t), [1, 2])
    assert mp.almosteq(form(0), 1)
    assert abs(form(2*s)) <= 2*delta/(2*s-2*delta)
    var = mp.quad(lambda u: p(u)/mp.sqrt(1-delta*u/s), [1, 2])
    assert 1 < var < 1/mp.sqrt(1-2*delta/s)
    assert mp.almosteq(mp.diff(form, 0)*delta, mp.quad(lambda u: p(u)/u, [1, 2]))
print("Order-five lattice minima, neutral window, slit bounds and soft controls passed")
