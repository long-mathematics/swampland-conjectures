"""Exact curvature, cutoff and constraint identities for the gauge-tube slice."""
from sympy import Function, Rational, atan, cancel, exp
from sympy import simplify, symbols, sqrt

r,z,d,a,h = symbols("rho z d a h",positive=True)
p = 1/(4*(1+r**2))
f = r**2/(1+r**2)

def lap2(F):
    return F.diff(r,2)+F.diff(z,2)

def lap3(F):
    return lap2(F)+F.diff(r)/r

def curvature():
    theta = symbols("theta")
    coords = r,z,theta
    u,q = [Function(k)(r,z) for k in ['u','q']]
    g = [u**4*exp(2*q),u**4*exp(2*q),u**4*r**2]
    def C(i,j,k):
        return cancel(((i==k)*1*g[i].diff(coords[j])+(i==j)*1*g[i].diff(coords[k])-
                      (j==k)*1*g[j].diff(coords[i]))/(2*g[i]))
    # Ricci trace, with no prior assumption on u or q beyond axisymmetry.
    R = 0
    for j in range(3):
        for i in range(3):
            R += (C(i,j,j).diff(coords[i])-C(i,j,i).diff(coords[j]))/g[j]
            R += sum(C(i,i,k)*C(k,j,j)-C(i,j,k)*C(k,i,j) for k in range(3))/g[j]
    assert simplify(R+8*exp(-2*q)*u**(-5)*(lap3(u)+u*lap2(q)/4)) == 0
    area = sqrt(g[1]*g[2])
    # Use the logarithmic derivative so the square-root branch cancels.
    assert simplify(area.diff(r)/area-1/r-q.diff(r)-4*u.diff(r)/u)==0
    assert simplify(lap3(p)+f.diff(r,2)/4+1/(2*(1+r**2)**2)) == 0
    print("Direct Ricci trace, distance cylinders and radial negative margin passed.")


def cutoff():
    x = sqrt(1+r**2)
    w = atan((z+d/2)/a)-atan((z-d/2)/a)
    assert simplify(w.diff(a,2)+w.diff(z,2)) == 0
    W = w.subs(a,x)
    wa = w.diff(a).subs(a,x)
    waa = w.diff(a,2).subs(a,x)
    assert simplify(lap2(W)+waa/x**2-wa/x**3)==0
    assert simplify(lap3(W)-lap2(W)-wa/x)==0
    residual = lap3(p*W)+lap2(f*W)/4+W/(2*x**4)
    assert simplify(residual-lap2(W)/4-p*wa/x)==0
    # Radial broad barrier.
    U = d*atan(r/d)/(2*r)
    assert simplify(U.diff(r,2)+2*U.diff(r)/r+d**2/(d**2+r**2)**2)==0
    print("Regularized strip angle, mixed-derivative cancellation and broad potential passed.")


def cylindrical_excess():
    # Gradients along the axis and in the plane enter with one inverse
    # metric per form index, the time derivative of the scalar with one.
    c, X, Y = symbols('c X Y', positive=True)
    v2 = 2*(c-X/h**2-Y/h**4)
    assert simplify(v2/(2*h**2)+X/h**4+Y/h**6-c/h**2) == 0
    # Integral over a plane of the thin source, divided by 2 pi.
    # int_0^infinity rho/(1+rho^2)^(3/2) d rho = 1.
    assert simplify((-1/sqrt(1+r**2)).diff(r)-r/(1+r**2)**Rational(3,2)) == 0
    print("Metric scale powers and transverse integrability passed.")


def symmetric_probe():
    # s = sin(pi * opening / 2), t = |time| / half-duration.
    s,t = symbols("s t", positive=True)
    u = (1+s)/2
    R2 = 1-s**2+s**2*t**2
    assert simplify(R2-(1-s*(1-t))**2 - 2*s*(1-s)*(1-t)) == 0
    assert simplify(1-s*(1-t)-u*t-(1-u)-(u-s)*(1-t)) == 0
    # Scales d^1/4 at distance d^3/4 from the end and fixed transverse units.
    x = Rational(1,4)
    y = Rational(3,4)
    assert 2*x < y < 1 and x < y*Rational(2,3)
    print("Two-sided chord, spacelike margin and relative length scales passed.")


if __name__ == "__main__":
    curvature()
    cutoff()
    cylindrical_excess()
    symmetric_probe()
