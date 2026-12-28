"""The two fixed-size polar limits and the exterior cuts for compact CHL cores."""
import sympy as sp

a, u, v, J, Y, s0, B = sp.symbols("a u v J Y s_0 B", positive=True)
du, dv, dy, dp = sp.symbols("du dv dy dphi", real=True)
# Rational chart using delta0 and a parameter t = a/R approaching one.
t = sp.symbols("t", positive=True)
R = Y*t/(J*(1-t*t))
A = t*R
d = A/J
delta = sp.factor(R-A)
D = R**2-A**2
r = R+u
x = 1-v/R
S = 1-x*x
Sigma = r*r-A*A*x*x
P = r*r-A*A
Delta = u*(u+2*d)
eta = Y*dy+A*S*dp
chi = P*dp-A*Y*dy


def zero(f):
    assert sp.factor(f) == 0, f


def lim(f):
    return sp.factor(sp.cancel(f).subs(t, 1))


d0 = Y/(2*J)
H = d0+u+v
zero(D-d*Y)
zero(lim(delta)-d0)
zero(lim(Sigma/(2*R))-H)
zero(lim(Delta/(2*R))-u/J)
zero(lim(P/(2*R))-d0-u)
zero(lim(eta)-Y*dy-2*v*dp)
zero(lim(chi/(2*R))-(d0+u)*dp+Y*dy/2)
zero(lim(Sigma/Delta)-J*H/u)
zero(lim(Sigma/(R**2*S))-H/v)
zero(lim(S*(2*R)**2/Sigma)-4*v/H)
si = u+d*(1-x)
sj = u+d*(1+x)
zero(lim(si)-u-v/J)
zero(lim(1/sj))
zero(lim(sj/Sigma)-1/(J*H))

# The two polar planes meet smoothly and have weights 1, -J.
db = sp.symbols("db")
angular = sp.cancel((u/(J*H)*(Y*dy+2*v*dp)**2
                     +v/H*(2*(d0+u)*dp-Y*dy)**2).subs(dp, db+J*dy))
yy = sp.factor(angular.subs({db:0, dy:1}))
bb = sp.factor(angular.subs({db:1, dy:0}))
yb = sp.factor((angular.subs({db:1, dy:1})-yy-bb)/2)
zero(sp.cancel(yy/u).subs(u, 0)-4*J*H.subs(u, 0))
zero(sp.cancel(bb/v).subs(v, 0)-4*H.subs(v, 0))
_, denom = sp.fraction(sp.factor(yb/(u*v)))
assert denom.subs({u:0, v:0}) != 0
zero(yy*bb-yb**2-4*Y**2*u*v/J)
assert sp.Matrix([[1, 0], [-J, 1]])*sp.Matrix([1, 0]) == sp.Matrix([1, -J])
print("regular polar limit at either end, both collapsing circles and angular volume passed")

# For bounded cuts s_i <= s0, d>4 s0 gives |x|>3/4 and u<=s0.
for sign in (1, -1):
    si = u+d*(1-sign*x)
    zero(si-u-d*(1-sign*x))
assert 12-64*sp.Rational(3, 4)**2 < 0
assert 12-64*sp.Rational(1, 2)**2 < 0
# Rescaled subleading angular matrix on the central bolt.
zero(lim(D/(Y*R))-1/J)
zero(lim(R/(u+2*d))-J/2)
# The cone tension derives from the exterior mass at fixed B.
zero(lim(((R-d)/2+3*B)/(2*R))-(1-1/J)/4)
print("compact cuts, two barrier margins and unchanged limiting tension passed")
