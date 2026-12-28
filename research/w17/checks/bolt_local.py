"""Harmonic field and sharp end weights for the rotating initial data."""
import sympy as sp
import mpmath as mp

r, x, R, a, J, Y, d, delta, b = sp.symbols("r x R a J Y d delta b", real=True)
u = r-R
D = R**2-a**2
P = r**2-a**2
S = 1-x**2
Delta = u*(u+2*d)
Sigma = r**2-a**2*x**2
eta = sp.Matrix([Y, a*S])
chi = sp.Matrix([-a*Y, P])
A = -sp.Matrix([1, 0])+D*r*eta/(Y*R*Sigma)
dual_basis = sp.Matrix.hstack(eta, chi).inv()
Ar = (dual_basis*A.diff(r)).applyfunc(sp.factor)
Ax = (dual_basis*A.diff(x)).applyfunc(sp.factor)
coeff = (dual_basis*A).applyfunc(sp.factor)
norm2 = Sigma*(coeff[0]**2/Delta+coeff[1]**2/S)
target = (u*(r+a*a/R)**2/(u+2*d)+a*a*S)/(Y**2*Sigma)


def zero(z):
    assert sp.factor(z) == 0, z


zero(norm2-target)
zero(Ar[1])
zero(Ax[0])
zero(Ar[0]**2+Ax[1]**2-(D/(Y*R))**2*((r+a*x)**(-4)+(r-a*x)**(-4))/2)
# Independent integral. The radial primitive is the negative half sum
# of 1/t^2 and its companion term for the other sign.
for sign in (1, -1):
    t = r+sign*a*x
    prim = -1/t+sign*a*x/t**2
    zero(prim.diff(r)-Sigma/t**4)
    zero(-prim.subs(r, R)-(x/(R+sign*a*x)).diff(x))
zero(Y*(D/(Y*R))**2*(1/(R+a)+1/(R-a))-2*D/(Y*R))
print("potential norm, both frame amplitudes and direct action integral passed")

for sign in (1, -1):
    si = u+d*(1-sign*x)
    sj = u+d*(1+sign*x)
    F = 1/(si+delta)
    op = sp.diff(Delta*sp.diff(F, r), r)+sp.diff(S*sp.diff(F, x), x)
    zero(op+2*delta*sj/(si+delta)**3)
    zero(((r-sign*a*x)-(si+delta)-(a-d)*(1-sign*x)).subs(delta, R-a))

# Test the regular coefficient of dpsi at the polar center and the
# transgression with e_y first and t_phi last before reordering.
coeffpsi = -1+a*r*(Y+a*J*S)/(J*R*Sigma)
zero(coeffpsi.subs({r:R, Y:J*D/a}))
theta = sp.Matrix([1, 0])
meridian = sp.Matrix([0, 1])
origin = meridian/J-theta
assert sp.Matrix.hstack(theta, origin).det() == 1/J
assert origin+theta == meridian/J
assert -sp.Matrix.hstack(theta, origin).det()/2 == -1/(2*J)
print("source identity and exterior period signs passed")

mp.mp.dps = 48
count = 0
for j in (3, 5, 7, 11, 35, 1001):
    for R0 in (10, 10**4, 10**8):
        y = mp.mpf(2)
        rr = mp.mpf(R0)
        aa = mp.sqrt(rr**2+(y/(2*j))**2)-y/(2*j)
        dd = aa/j
        hh = rr-aa
        for uu in (0, hh, y, rr, rr*10):
            for xx in (0, mp.mpf(2)/3, 1-hh/rr, 1):
                ss = [uu+dd*(1+sg*xx) for sg in (-1, 1)]
                tt = [hh+uu+aa*(1+sg*xx) for sg in (-1, 1)]
                area = tt[0]*tt[1]
                wstar = sum(2*hh*ss[1-i]/(area*(ss[i]+hh)**3) for i in (0, 1))
                assert wstar >= hh/(j*tt[0]**4)
                assert tt[1] <= 2*j*ss[1]
                val = (uu*(rr+uu+aa**2/rr)**2/(uu+2*dd)+aa**2*(1-xx**2))/area
                assert val <= 4*j+1
                count += 1
print(count, "weight comparisons at both geometric scales passed")
