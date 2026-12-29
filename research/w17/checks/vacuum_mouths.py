"""Integral mouths. Energy dominance, flux split, conformal jump and barrier."""
from sympy import symbols, diff, pi, log, Function, sqrt, factor


def zero(x):
    assert factor(x) == 0, x


# Write M=2f+b, A0=f*t and D=1-y, keeping 0<t<1, 0<y<1.
f, b, t, y = symbols("f b t y", positive=True)
M = 2*f+b
A = f*t+(M-f*t)*t*y
zero(A.subs(t, 1)-(M-(M-f)*(1-y)))
zero(A.subs(y, 0)-f*t)
zero(A.subs(t, 0))
zero(A.diff(t)-f*(1-y)-y*(f+2*f*(1-t)+b))
zero(A.diff(y)-f*t-t*(f*(1-t)+b))
zero((M-f)**2-f**2-b*(2*f+b))
# Angular collar. At the south pole the original tube has entered completely.
u, m = symbols("u m", real=True)
angular = m*(1+u)/(4*pi)
zero(2*pi*(angular.subs(u, -1)-angular.subs(u, 1))+m)
zero(2*pi*(f-angular.subs(u, 1))-(2*pi*f-m))
zero(angular.subs(u, 4*pi*f/m-1)-f)

# Scalar constraint before and after the conformal change.
p, lap, R, Q, V, W, E = symbols("p lap R Q V W E", real=True)
Rnew = p**(-5)*(-8*lap+R*p)
residual = Rnew-2*Q/p**4-8*(V+W)/p**8
zero(residual.subs(R, 8*(V+E)+2*Q)*p**5/8-(-lap+(V+E)*p-(V+W)/p**3))
zero(((1+p)-(1+p)**(-3))-p*(1+1/(1+p)+1/(1+p)**2+1/(1+p)**3))

# Robin matching and conversion of the collar equation.
r, rho, ell = symbols("r rho ell", positive=True)
w = Function("w")(ell)
psi = w.subs(ell, log(r/rho))/sqrt(r)
zero(r*sqrt(r)*(-psi.diff(r)-psi/(2*r))
     + w.diff(ell).subs(ell, log(r/rho)))
P = -psi.diff(r, 2)-2*psi.diff(r)/r-m*m*psi**(-3)/(64*pi*pi*r**4)
cyl = -w.diff(ell, 2)+w/4-m*m*w**(-3)/(64*pi*pi)
zero(r*r*sqrt(r)*P-cyl.subs(ell, log(r/rho)))
# Positivity at a pole in the comparison function.
G = 1/r
zero(-G.diff(r)-G/(2*r)-1/(2*r*r))

# Sign of the source in the test against the potential.
z = symbols("z", nonnegative=True)
source = (V+W)/(1+z)**3-(V+E)*(1+z)
zero(source+V*z-(W/(1+z)**3-E*(1+z)+V*((1+z)**(-3)-1)))
# Conformal mean curvature of a level cylinder with radial lapse N.
# Differentiate the area element directly before comparing the trace formula.
psi = Function("psi")(r)
N = Function("N")(r)
area = r*psi**4
zero(area.diff(r)/(N*psi**2*area)-1/(N*psi**2)*(1/r+4*psi.diff(r)/psi))
print("Mouth flux, energy dominance, Robin collar, charged constraint and mass signs passed.")
