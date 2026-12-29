"""Crossing, the graviton contraction and the angular cut cancellation."""
from fractions import Fraction
from math import factorial
import sympy as sp
import mpmath as mp

b, r, x, s, m, a = sp.symbols("b r x s m a", positive=True)
T = m**2*r
U = -T/(1+b*r)
transfer = -m**2*b*r**2/(1+b*r)
zC = 1-2*b*(1+r)/(1+b*r)
assert sp.cancel(transfer+T+U) == 0
assert sp.cancel(T*U-m**2*transfer/b) == 0
assert sp.cancel(1/T+1/U+b/m**2) == 0
assert sp.cancel(1+2*(T+m**2)*transfer/T**2-zC) == 0
assert sp.cancel(r*transfer.diff(r)/transfer-(2+b*r)/(1+b*r)) == 0
assert sp.cancel(1+zC-2*(1-b)/(1+b*r)) == 0
assert Fraction(2, 1)/Fraction(6, 5) > Fraction(3, 2)
assert Fraction(2, 1)/Fraction(4, 5) == Fraction(5, 2)

eta = sp.diag(1, -1, -1, -1, -1, -1)
eye = sp.eye(6)


def norm(w):
    return (w.T*eta*w)[0]


def reflect(w):
    return eye-2*w*w.T*eta/norm(w)


def vertex(u, v, S):
    return u*v.T+v*u.T-eta*S/2


def contraction(k1, k2, p1, p2):
    S = norm(k1+k2)
    assert norm(k1) == norm(k2) == 0 and k1+k2 == p1+p2
    assert sp.simplify(norm(p1)-1) == sp.simplify(norm(p2)-1) == 0
    t, u = (norm(k-p1)-1 for k in (k1, k2))
    h = vertex(k1, k2, S)*eta
    g = vertex(p1, p2, S)*eta
    assert sp.simplify((h*g).trace()-h.trace()*g.trace()/4+t*u) == 0
    B = reflect(p1)*reflect(p1-p2)
    assert (B*(-p2)-p1).applyfunc(sp.simplify).is_zero_matrix
    assert (B.T*eta*B-eta).applyfunc(sp.simplify).is_zero_matrix
    return sp.simplify(t*u/S)


for tau0 in [sp.Rational(7, 4), 2, sp.Rational(23, 10)]:
    for bb in [sp.Rational(2, 3), sp.Rational(8, 9)]:
        E = sp.sqrt(tau0)
        p = sp.sqrt(tau0-1)
        z = sp.sqrt((tau0-1/bb)/(tau0-1))
        assert 0 < z < 1
        k1 = sp.Matrix([E, E, 0, 0, 0, 0])
        k2 = sp.Matrix([E, -E, 0, 0, 0, 0])
        p1 = sp.Matrix([E, p*z, p*sp.sqrt(1-z**2), 0, 0, 0])
        assert contraction(k1, k2, p1, k1+k2-p1) == 1/bb

tmp = b*r**2/(16*(1+b*r))
xx = (sp.sqrt(1+4*tmp)-1)/(sp.sqrt(1+4*tmp)+1)
assert sp.simplify(xx/(1-xx)**2-tmp) == 0
assert sp.limit(xx**2/(r**4*b**2), r, 0) == sp.Rational(1, 256)
assert sp.simplify(r*xx.diff(r)/xx-(1-xx)/(1+xx)*(2+b*r)/(1+b*r)) == 0
L, H = sp.Rational(2, 3), sp.Rational(8, 9)
mp.mp.dps = 60
lo, hi = mp.mpf(2)/3, mp.mpf(8)/9
for n in (2, 3, 5, 7):
    pp = sp.diff((b-L)**n*(H-b)**n, b, n).expand()
    for j in range(n):
        assert sp.integrate(pp*(1-2*b)**j, (b, L, H)) == 0
    h0 = mp.quad(lambda t: factorial(n)*((t-lo)*(hi-t))**n/t**(n+1), [lo, hi])
    w = sp.lambdify(b, pp, "mpmath")
    assert h0 > 0
    assert mp.almosteq(mp.quad(lambda t: w(t)/t, [lo, hi])/h0, 1, abs_eps=mp.mpf("1e-37"))

# A concentrating atom at r=N^(-1/2) on the elastic cut. Use the exact even
# arc average by integrating the paired Poisson kernel analytically.
theta = mp.pi/18


def h(t):
    return mp.atan(mp.tan(theta)*(1-t*t)/(1+t*t))/theta


def response(t, N, high):
    rr = 1/mp.sqrt(N)
    q = t*rr*rr/(16*(1+t*rr))
    y = (mp.sqrt(1+4*q)-1)/(mp.sqrt(1+4*q)+1)
    J = (1-y)/(1+y)*(2+t*rr)/(1+t*rr)
    W = mp.exp(N*(h(y)-1)/(t*t))
    z = 1-2*t*(1+rr)/(1+t*rr)
    shape = 2/(1-z) if high else z**2
    # n=3, evaluated in centered coordinates
    v = (2*t-lo-hi)/(hi-lo)
    return W*J*shape*(5*v**3-3*v)/2


denom = mp.quad(lambda t: (5*((2*t-lo-hi)/(hi-lo))**3-3*(2*t-lo-hi)/(hi-lo))/t, [lo, hi])
for high in [False, True]:
    last = mp.inf
    for N in [10**4, 10**8, 10**12]:
        ans = mp.quad(lambda t: response(t, N, high), [lo, hi])/denom
        err = abs(ans-int(high))
        assert err < last
        last = err
    assert last < mp.mpf('0.0001')
print("elastic and pair kinematics, tensor trace, finite angular modes and pole control passed")
