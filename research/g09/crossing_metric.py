"""Leading metric at the crossing (q1,q2)=(1,0) of the conifold divisor and large volume,
for the complete intersection of bidegrees (1,1),(1,4) in P1xP4.

exp(-K) is evaluated from the prepotential F=-(5 t2^3+12 t1 t2^2)/6 - (i/(8 pi^3)) 16 Li3(q1),
without the constant term and the terms of order q2. The script checks
  Y^2 g = [[36/25,3/5],[3/5,3/4]] + diag((16 Y^2/(pi E)) log(1/|t1|), 0) + O(|t1| + 1/Y),  Y = Im t2,
by comparing with numerical second derivatives of K. This is a check, not part of the proof.
"""
from mpmath import mp, mpf, mpc, polylog, pi, log, exp
mp.dps = 60

def pair(F, G, y):                       # i[2(F-Fbar) - y(F'+F'bar)], y = t - tbar
    return (1j*(2*(F-F.conjugate())-y*(G+G.conjugate()))).real
def cubic(y1, Y): return (5*Y**3+12*y1*Y**2)*mpf(4)/3
def E(x1, y1, Y):
    t = mpc(x1, y1); c = -1j/(8*pi**3)*16
    return cubic(y1, Y)+pair(c*polylog(3, exp(2j*pi*t)), c*2j*pi*polylog(2, exp(2j*pi*t)), 2j*y1)

# normalization of the cubic part against F itself
t1, t2 = mpc('.1', '.3'), mpc('.2', 5)
F = -(5*t2**3+12*t1*t2**2)/6; F1 = -2*t2**2; F2 = -(15*t2**2+24*t1*t2)/6
full = (1j*(2*(F-F.conjugate())-(t1-t1.conjugate())*(F1+F1.conjugate())-(t2-t2.conjugate())*(F2+F2.conjugate()))).real
assert abs(full-cubic(mpf('.3'), mpf(5))) < mpf(10)**-45

def metric(t, Y):
    h = abs(t)*mpf(10)**-12; H = mpf(10)**-12
    K = lambda a, b, c: -log(E(t.real+a, t.imag+b, Y+c)); k0 = K(0, 0, 0)
    g11 = (K(h,0,0)+K(-h,0,0)+K(0,h,0)+K(0,-h,0)-4*k0)/h**2/4
    g22 = (K(0,0,H)+K(0,0,-H)-2*k0)/H**2/4
    mixed = lambda a, b: (K(a,b,H)-K(a,b,-H)-K(-a,-b,H)+K(-a,-b,-H))/(4*h*H)/4
    return g11, mpc(mixed(0, h), mixed(h, 0)), g22

print('|t1|       Y     errors of Y^2 g11, Y^2 g12, Y^2 g22     largest error / (|t1|+1/Y)')
worst = 0
for t in (mpc('1e-2', '2e-3'), mpc('-1e-3', '1e-3'), mpc('-1e-5', '1e-5'), mpc('1e-9', '3e-9')):
    for Y in map(mpf, (5, 20, 80, 320, 5000)):
        a, b, d = metric(t, Y); L = 16/(pi*E(t.real, t.imag, Y))*log(1/abs(t))
        err = [(a-L)*Y**2-mpf(36)/25, abs(b*Y**2-mpf(3)/5), d*Y**2-mpf(3)/4]
        r = max(map(abs, err))/(abs(t)+1/Y); worst = max(worst, r)
        print('%.1e %6d   %9.5f %9.5f %9.5f     %.2f' % (abs(t), Y, *map(float, err), r))
        assert a*d-abs(b)**2 > 0
print('largest ratio %.2f' % worst); assert worst < 10
print('all checks passed')
