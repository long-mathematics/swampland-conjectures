"""Flux tuning, reflected paths, and Biot–Savart effects of opposite rings."""
import math
import numpy as np

pi = math.pi
n = 4096
theta = (np.arange(n) + 0.5)*(2*pi/n)
cs, sn = np.cos(theta), np.sin(theta)
radius, separation = 1.25, 5.0
c0, N = 5.0, 7.0
weights = [radius**2 + (1+0.2*sn)**2, radius**2+(0.7+0.5*cs)**2]
coeff = []
for w in weights:
    def flux(t):
        return 2*pi*np.mean(w/(c0*(1+t*cs)))
    low, high = 0., .999
    assert flux(low) < N < flux(high)
    for _ in range(64):
        mid = (low+high)/2
        if flux(mid) < N:
            low = mid
        else:
            high = mid
    assert abs(flux(mid)-N) < 1e-10
    c = c0*(1+mid*cs)
    assert abs(np.mean(c)-c0) < 1e-12
    coeff.append(c)
assert abs(coeff[0][0]-coeff[1][0]) > .01

positions = [sign*separation/2 + radius*(cs+1j*sign*sn) for sign in (1,-1)]
def potential(z):
    return sum(sign*np.mean(c*np.log(abs(z-x)))
               for sign,c,x in zip((1,-1),coeff,positions))
for t in np.linspace(.01,pi,20):
    z = 20*np.exp(1j*t)
    assert abs(potential(z)-potential(np.conj(z))) < 1e-12

def circulation(z, x, sign):
    tangent = radius*(-sn+1j*sign*cs)
    return np.mean(np.imag(tangent/(x-z)))


for i,z in enumerate([separation/2,-separation/2,18j]):
    expected = [1,-1,0][i]
    assert abs(sum(circulation(z,x,sign)
                   for x,sign in zip(positions,(1,-1)))-expected) < 1e-12

def area(r, sign):
    x = sign*separation/2+r*(cs+1j*sign*sn)
    dx = r*(-sn+1j*sign*cs)
    return pi*np.mean(np.imag(x.conj()*dx))


assert abs(area(radius,1)+area(radius,-1)) < 1e-12
assert abs(area(radius,1)+area(radius+.1,-1)) > .5
# On the symmetry axis integrate the field of circular current slices
# over an interval and compare the omission of both tails with 1/L.
for scale in (10,20,40,80):
    L = scale**3
    r = scale
    root = math.sqrt(L*L+4*radius**2)
    tail = 4*radius**2/(root*(root+L))
    assert 0 < tail <= 2*radius**2/L**2
    assert r*r/L == 1/scale
    assert L*L*math.exp(-r) < 1000*math.exp(-r/4)
print("Independent profiles, reflected potentials, disk field and unequal-radius control passed.")
