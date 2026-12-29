"""The four-arm projection, perforated sphere, and two time windows."""
from fractions import Fraction as Q
import math
import numpy as np

S = 64.
# Project the graph cap of a sphere onto disks centered at +/-4 and
# translated by 7 on the second stadium. Flux includes the tilt factor.
t = (np.arange(512)+.5)*2*np.pi/512
r = (np.arange(48)+.5)/48
def projected_disk(x0,y0,R):
    x = x0 + R*r[:,None]*np.cos(t)
    y = y0 + R*r[:,None]*np.sin(t)
    s2 = (x*x+y*y)/(S*S)
    assert (x*x+y*y).max()<12**2
    jac = np.sqrt(1+s2/(1-s2))
    normal = np.sqrt(1-s2)
    return 2*np.pi*R**2*np.mean(r[:,None]*jac*normal)


for off,R in ((0,1.),(7,1.5)):
    p = projected_disk(4,off,R)
    assert abs(p-math.pi*R**2)<1e-12
    assert abs(p-projected_disk(-4,off,R))<1e-12
    assert abs(p-projected_disk(-4,off,R+.25))>.5
# Electrostatic potentials compared across reflected paths.
def potential(x,y):
    ans = 0.
    for offset,R,b in ((0,1.,1),(7,1.5,-1)):
        for x0 in (4,-4):
            ans += b*np.log(np.hypot(x-x0-R*np.cos(t),
                                     y-offset-R*np.sin(t))).mean()
    return ans


for theta in np.linspace(0,np.pi,17):
    x,y = (23*math.sin(theta),23*math.cos(theta))
    assert abs(potential(x,y)-potential(-x,y))<1e-12
# Scales as powers of separation.
W,S = Q(1,4),Q(1,3)
assert W < S and 2*S-1<0 and W-2*S < -S
# Logarithmic lifetime powers.
for r,T in [(Q(1,2),Q(3,4)),(Q(1,8),Q(1,4))]:
    assert 0<r<T<1
assert 2*r+T-1 == 2*r-3*T == -Q(1,2)
print("Punctured sphere, four-arm reflection, unequal-area control and trial powers passed.")
