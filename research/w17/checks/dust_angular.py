"""Fixed angular momentum derivative and quantized shell flux."""
import sympy as s

v, k, a, h, fa, fc, force = s.symbols("v k a h fa fc force", positive=True)
B = (a-k*v*v)/(v*s.sqrt(1-v*v))  # specific charge times magnetic field
Gv = -2*k*v-B*(1-2*v*v)/s.sqrt(1-v*v)
der = fa-h*a+v*v*(fc+h*k)+((h-k)*B+force*v*s.sqrt(1-v*v))*v*s.sqrt(1-v*v)
der += Gv*(-a*(1-v*v)/v)
expect = fa+v*v*fc+force*v*v*(1-v*v)+k*k*v*v+a*a*(1-2*v*v)/v**2
assert s.factor(der-expect) == 0
m, x, t, e = s.symbols("m x t e", positive=True)
D, W = m*m-4*x, m*(1-m)+2*x
v2 = D/(m*(2-m))
e2 = (4*s.sqrt(x*(1-x))/(m*(2-m)))**2/(v2*(1-v2))
assert s.factor(e2-8*(1-x)*x/(D*W)) == 0
assert s.factor(e2*x/(1-x)*(1-v2)/v2-(4*x/D)**2) == 0
assert s.factor((4*x/D)/(1+4*x/D)-4*x/m**2) == 0
eq = e**2*m*(1-t)*(1-m+m*t/2)-2*t*(1-t*m*m/4)
assert s.factor(eq.subs(e**2, e2.subs(x, t*m**2/4))) == 0
assert s.factor(eq.subs(m, 2*t/e**2).diff(t).subs(t, 0)) == 0
for charge in [s.Rational(1, 3), 1, 2, 10]:
    for J in [1000, 10000, 100000]:
        target = s.Rational(2, 5)
        frac = target/J
        root = min(s.solve(eq.subs({t:frac, e:charge}), m))
        assert 0 < root < 1
        assert abs(float(root/(2*frac/charge**2))-1) < .01
print("Radial derivative, canonical angular fraction and weak shell solutions passed.")
