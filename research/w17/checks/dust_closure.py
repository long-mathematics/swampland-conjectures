"""Finite magnetic cylinder, spherical collar and ADM mass tests."""
import sympy as s

t, u, a, b, H, K, rho, f, z, lap, Hp, kk = s.symbols(
    "t u a b H K rho f z lap Hp kk", positive=True)
J = (1+a*t)*(1+b*t)
He = s.diff(J, t)/J
Ke = a*b/J
assert s.cancel(s.diff(He, t)+He**2-2*Ke) == 0
ut = (u*u*lap+(Hp+(H*H+kk)/2+z*z)*u+(8*s.pi*rho+f*f-K)*u**3)/H
scalar = 2*K-(H*H+kk)/u**2-2*(Hp/u-H*ut/u**2)/u-2*lap/u
assert s.simplify(scalar-16*s.pi*rho-2*f*f-2*z*z/u**2) == 0
flow = ut.subs({Hp:2*K-H**2, kk:H**2-2*K, rho:0})
m1 = 2*K*(1-1/u)+H*flow/u**2
m2 = K*(1-1/u**2)+H*flow/u**3
assert s.simplify(m1-(lap+2*K-K/u-(K-f*f)*u+z*z/u)) == 0
assert s.simplify(m2-(lap/u+f*f+z*z/u**2)) == 0
assert s.simplify((1-1/u)-(1-1/u**2)/2-(1-1/u)**2/2) == 0

# Geodesic curvature and angular Jacobi coordinate on a parallel leaf.
q, qp, R, C1, C2, p, V = s.symbols("q qp R C1 C2 p V")
st, ct, sp = s.sin(q), s.cos(q), s.sin(p)
pp = (-C2*ct**2 + C1*st*qp)/sp
gauss = pp*sp/R
assert s.simplify(gauss+(C2*ct**2-C1*st*qp)/R) == 0
mean_i, mean_e = qp+(C1/R+V)*st, pp+sp/R
diff = -C2*ct**2/sp+(sp-C1*st)*(1/R-qp/sp)-V*st
assert s.simplify(mean_e-mean_i-diff) == 0

# Honest powers of M on a strict weak branch parametrized by m=1/8.
m = s.Rational(1, 8)
den = 1-m+m**2
pt, pz, pc = m/den, -m*(1-m)/den, (1-m)/den
assert pt+pz+pc == pt**2+pz**2+pc**2 == 1
assert pz < 0 < pc < 1 and 1-pz > 1 and (1-pz)+pz == 1
print("Spherical collar, both mass identities and cap curvature checks passed.")
