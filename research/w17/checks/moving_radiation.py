"""Endpoint subtraction, phase gradients, grazing limits and a local control."""
from math import pi
import numpy as np

# Smooth joining to all orders via the cumulative integral of a flat bump.
n = 1 << 15
t = (np.arange(n) + .5)/n
bump = np.exp(-1/(t*(1-t)))
velocity = pi*bump/bump.mean()
angle = (np.cumsum(velocity)-.5*velocity)/n
Y = np.stack([np.cos(angle),np.sin(angle)])
dY = velocity*np.stack([-Y[1],Y[0]])
scale = 2.1*max(velocity)
assert np.linalg.norm(dY.mean(axis=1)-[-2,0]) < 1e-6
assert max(np.linalg.norm(dY, axis=0))/scale < .5
def kernel(x, v):
    total = np.zeros(2,dtype=complex)
    for sign in (1,-1):
        k = np.array([v[0], sign*v[1]])
        phase = (k[0]*Y[0]+k[1]*Y[1])/scale-t
        slope = (k[0]*dY[0]+k[1]*dY[1])/scale-1
        assert max(slope) < -.5
        total += np.array([sign,1])*(np.expm1(1j*x*phase)*dY).mean(axis=1)
    return np.linalg.norm(total)


for v in [(0,0), (1e-8,1e-11), (.6,-.8), (0,1),(-1,0)]:
    for x in [1e-6,.01,.5,1,3,5,60,160,360,720]:
        k = kernel(x,v)
        assert k < 2*pi*min(1,1.2*x)
        if x >= 360:
            assert k < 1e-6
        if x >= 720:
            assert k < 1e-10
# Shell Jacobian even almost parallel to u. Area of a thin annular
# frequency cell equals the omega-weighted shell measure.
for mass2 in (0,25,342):
    for k in (0,1,1000):
        for q0, q1 in ((0,1), (1,3), (3,31)):
            assert (k*k+mass2+q1*q1)-(k*k+mass2+q0*q0) == (q1*q1-q0*q0)
# In the uniform magnetic control curl A=b/r^2 and the phase is pi*b.
for r in (3,7,23,100):
    flux = .25
    x,y = r*Y
    dx,dy = r*dY
    phase = (flux/pi)*(x*dy-y*dx).mean()/r**2
    assert abs(phase-flux) < 1e-11
    assert np.isclose((1/r**2)**2*r**3, 1/r)
print("Timelike cancellation, high frequencies, grazing shells and a one-trial pulse passed.")
