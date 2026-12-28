"""Independent identities for long scalar-flat segments and their two throats."""
import mpmath as mp
import sympy as sp

r, x, R, a, J, Y, d, b = sp.symbols("r x R a J Y d b", real=True)
m = R-d
Q2 = R**2+a**2-2*R*d
D = R**2-a**2
u = r-R
P = r**2-a**2
S = 1-x**2
delta = u*(u+2*d)
sigma = r**2-a**2*x**2
W = 2*m*r-Q2
eta, chi = sp.Matrix([Y, a*S]), sp.Matrix([-a*Y, P])
H = (delta*eta*eta.T+S*chi*chi.T)/sigma


def zero(z):
    assert sp.factor(z) == 0, z


zero(H.det()-Y**2*S*delta)
zero(H[0, 0]/Y**2-1+W/sigma)
B = -H[0, 1]/H[0, 0]
zero(B-a*S*W/(Y*(delta+a*a*S)))
zero(B-D/(a*Y)-(2*m*a*S*u-(D/a)*delta)/(Y*(delta+a*a*S)))
zero(B.subs(r, R)-D/(a*Y))
zero(B.subs(x, 1))
zero(sp.diff(sp.log(delta*sigma), r)/2-r/sigma-(u+d)/delta)
zero((delta*x**2+r**2*S)/sigma-1+W*x**2/sigma)
print("orbit connection, level expansion and axial Lipschitz bound passed")


def lap(z):
    return sp.diff(delta*sp.diff(z, r), r)+sp.diff(S*sp.diff(z, x), x)


for sign in (-1, 1):
    si = r-m+sign*d*x
    sj = r-m-sign*d*x
    zero(lap(si)-2*sj)
    zero(delta*si.diff(r)**2+S*si.diff(x)**2-si*sj)
    zero(lap(1/si))
# On u >= 12 b even the crude first bound is strict.
zero((u+d)/delta-1/(2*u)-1/(2*(u+2*d)))
psi, zeta = sp.symbols("dpsi dzeta")
dtau, dphi = Y*psi-R*zeta, J*psi
zero((dtau+a*S*dphi)/R-(Y/R+a*J*S/R)*psi+zeta)
zero(((P*dphi-a*dtau)-J*(P-D)*psi-a*R*zeta).subs(Y, J*D/a))
G, Z = sp.symbols("g_psizeta g_zetazeta", positive=True)
zero(-(-Y/R)*(G/J+Y*Z/(J*R))/((Y/R)**2*Z)-1/J-R*G/(J*Y*Z))
print("two harmonic factors, radial inequality and developed connection passed")

# Check the difference of squared Maxwell amplitudes without using Ricci.
bt = sp.Matrix.hstack(eta, chi)
pot = -x*chi/sigma
fr = (bt.inv()*pot.diff(r)).applyfunc(sp.factor)
fx = (bt.inv()*pot.diff(x)).applyfunc(sp.factor)
zero(fr[1])
zero(fx[0])
zero(fx[1]**2-fr[0]**2-1/sigma**2)
theta, k = sp.symbols("theta k", real=True)
f = 1-k**2*sp.sin(theta)**2
total_deriv = sp.diff(sp.sin(theta)*sp.cos(theta)/sp.sqrt(f), theta)
zero(sp.trigsimp((1-k**2)/f**sp.Rational(3, 2)-sp.sqrt(f)+k**2*total_deriv))
print("bolt acceleration and elliptic integral identity passed")

mp.mp.dps = 52
for j in (3, 5, 7, 31):
    y = mp.mpf(9)/5
    for rr in (y*10**2, y*10**5, y*10**9):
        aa = mp.sqrt(rr**2+(y/(2*j))**2)-y/(2*j)
        dd = aa/j
        qq2 = rr**2+aa**2-2*rr*dd
        mod = (aa/rr)**2
        E = mp.ellipe(mod)
        length = 2*rr*E
        accel = -2*qq2*E/(rr*(rr**2-aa**2))
        assert length > 2*rr
        integrand = lambda t: (rr**2-aa**2*mp.cos(t)**2)**(-mp.mpf("1.5"))
        via_quad = -2*qq2*mp.quad(integrand, [0, mp.pi/4, mp.pi/2])
        assert abs(via_quad/accel-1) < mp.mpf("1e-36")
        if rr > 10**8*y:
            assert abs(accel*y/(-4*(j-1))-1) < mp.mpf("1e-7")
            assert abs((rr-dd)/(2*length)-(1-mp.mpf(1)/j)/4) < mp.mpf("1e-7")
        eta0 = mp.mpf(5)/4 if j == 3 else mp.mpf(9)/10
        assert 2*mp.sin(mp.pi/(2*j)) < eta0
        scale = (rr*y**2)**(mp.mpf(1)/3)
        assert y < scale < mp.sqrt(rr*y)
        assert scale**3/(rr**2*y**2) < scale**2/(rr*y)
print("12 length, acceleration, mass and charged-trajectory scale comparisons passed")
