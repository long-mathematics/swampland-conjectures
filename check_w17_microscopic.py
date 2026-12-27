"""W17 checks for the response, tensor-index and transfer-energy notes.

Run with Python 3, NumPy, SciPy and SymPy. Numerical checks use dimensionless
units. They do not establish the physical wall theory or the anomaly matching.
"""
from collections import Counter
from itertools import combinations, product
import math

import numpy as np
from scipy.integrate import quad
from scipy.special import ellipk, hyp1f1, iv, kv, roots_legendre
import sympy as sp


def close(x, y, tol=2e-9):
    assert abs(x - y) <= tol * (1 + abs(y)), (x, y, tol)


def response():
    t, s, n, x, p, r, u, a, b, c = sp.symbols("t s n x p r u a b c")
    frac = sp.Rational
    poly = a*u**4 - (b*(p+n*n) + c*r*r)*u**2
    descent = (poly.subs(u, n*t)/n).cancel().subs({n: -2*x/3, r: 4*x/3})
    k3 = 6*descent.expand().coeff(x, 3)
    k1 = -24*descent.expand().coeff(p).coeff(x)
    anomaly = ((9*k3-3*k1)/32).expand()
    assert (anomaly-2*(b+c)*t**2+a*t**4/2).expand() == 0
    parent = anomaly.subs({a: 1, b: frac(1, 2), c: 4})
    assert parent.subs(t, 1) == frac(17, 2)
    assert parent.diff(t)/2 == 9*t-t**3
    assert 16*frac(162, 1536)*frac(16, 3) == 9

    p9 = [frac(i, 3) for i in [2]*3+[-1]*6]
    p7 = [frac(i, 3) for i in [2, -1, -1]]
    pc = [frac(i, 3) for i in [1, 1, -2]]
    tang = 2*p9+[i+j for i, j in combinations(p9, 2)]
    assert Counter(abs(i)*3 for i in tang) == {1: 30, 2: 21, 4: 3}
    assert [sum(i**j for i in tang) for j in (2, 4)] == [18, 14]
    unit = sum(abs(i)*sp.frac(abs(i))*(1-sp.frac(abs(i))**2) for i in tang)
    assert unit == frac(28, 3) and unit/18 == frac(14, 27)
    weights = [(i+j, j) for i in pc for j in p9+p7]
    assert Counter(i for i, _ in weights) == {1: 8, -1: 8, 0: 20}
    assert [sum((i+j)*j for i in pc for j in block) for block in (p9, p7)] == [6, 2]
    ahyp = sum(((i*s+j*t)**2)/24-((i*s+j*t)**4)/48
               for i in pc for j in p9+p7)
    D = (sum((i*s)**2 for i in pc)-sum((j*t)**2 for j in p9+p7))/2
    ags = -13*D/2-D**2/4
    assert ((ahyp+ags).diff(t)-parent.diff(t)).expand() == 0
    assert ahyp.diff(t).subs({s: 1, t: 1}) == 0
    block = [s*i for i in p9]+[t*i for i in p7]
    h2, h4 = [sum(v**j for v in block) for j in (2, 4)]
    ad = 27*h2/8-(h2*h2+h4)/16
    assert [ad.diff(w).subs({s: 1, t: 1})/2 for w in (s, t)] == [6, 2]
    print("anomaly / independent colour, flavour and block derivatives / weight sums passed")


def tensor():
    # Direct evaluation of the derivative of the equivariant character.
    roots = [np.exp(2j*np.pi*i/3) for i in (1, -1)]
    count = 0
    for d in (-2, 2, 4, 8):
        phases = {}
        for qs in product((0, 1, -1), repeat=6):
            for vs in ((0,)*6, (1, 1, 0, 0, 0, 0), (2, 0, 0, 0, 0, 0),
                       (-1, -2, 3, -3, 2, 1), (d//2, d//2, 0, 0, 0, 0)):
                assert sum(vs) % 2 == 0
                fixed = []
                for z in roots:
                    num = sum(z**q+z**(-q) for q in qs)
                    dn = sum(v*(z**q-z**(-q)) for q, v in zip(qs, vs))
                    den = z-z**(-1)
                    dd = d*(z+z**(-1))/2
                    fixed.append(dn/den-num*dd/(den*den))
                x = (2*sum(q*q for q in qs)-1) % 3
                b = (sum(q*v for q, v in zip(qs, vs))-d) % 3
                turns = sum(fixed)/6
                assert abs(turns.imag) < 1e-12
                phase = round(turns.real*3) % 3
                close(np.exp(2j*np.pi*turns), np.exp(2j*np.pi*(b+d*x)/3))
                assert phases.setdefault((x, b), phase) == phase
                if qs == (1, 1, 0, 0, 0, 0) and vs == (d//2, d//2, 0, 0, 0, 0):
                    assert max(map(abs, fixed)) < 1e-12
                count += 1
        assert len(phases) == 9 and phases[0, 0] == 0
    print(f"half index / {count} rotation and lift cases / all 9 background pairs passed")


def pauli_integral(alpha, log_radius, shape):
    # R = 1. Direct matching for a unit-radius flux shell and a uniform
    # magnetic disk. The former jumps in radial derivative by ∓alpha.
    # Use small-x stable recurrences, without substituting a limiting c.
    z, wt = roots_legendre(120)
    ans = 0.
    for lo, hi in zip((0., .01, .5, 3., 12.), (.01, .5, 3., 12., 32.)):
        y = lo+(1+z)*(hi-lo)/2
        x = y*math.exp(-log_radius)
        total = np.zeros_like(y)
        for m in range(-6, 8):
            l = abs(m-alpha)
            j = abs(m)
            for spin in (-1, 1):
                if shape == "shell":
                    base = j+spin*alpha
                    inc = x*iv(j+1, x)/iv(j, x)
                else:
                    assert shape == "disk"
                    base = j-alpha
                    a = (j-m+1+spin)/2+x*x/(4*alpha)
                    inc = (2*alpha*a/(j+1) * hyp1f1(a+1, j+2, alpha)
                           / hyp1f1(a, j+1, alpha))
                top = x*iv(l+1, x)+((l-base)-inc)*iv(l, x)
                bot = x*kv(l-1, x)+((l+base)+inc)*kv(l, x)
                total -= spin*top/bot*kv(l, y)**2
        ans += np.dot(wt, total*y**3)*(hi-lo)/2
    return ans


def pauli():
    for nu in (0, 1/3, 2/3, 1):
        val = quad(lambda y: y**3*kv(nu, y)**2, 0, np.inf, epsabs=1e-12)[0]
        close(val, math.gamma(2+nu)*math.gamma(2-nu)/3)
    log_moment = quad(lambda y: y**3*(kv(0, y)**2+kv(1, y)**2)
                      * (math.log(2/y)-np.euler_gamma), 0, np.inf)[0]
    close(log_moment, 0.)
    for shape, d in (("shell", .5), ("disk", (math.e-1)/2)):
        for alpha in (1/3, 2/3, 4/3):
            nu = alpha % 1
            close(pauli_integral(alpha, 18, shape), 2*nu*(1-nu**2)/3, 2e-5)
        # A common O(1/L) bias remains in the inverse. Extrapolate it out.
        offsets = [1/pauli_integral(1., L, shape)-L for L in (10., 20., 40.)]
        estimate = (offsets[0]-6*offsets[1]+8*offsets[2])/3
        print(f"integer-flux {shape} inferred offset {estimate:.7f}, predicted {d:.7f}")
        close(estimate, d, 3e-4)
        assert abs(offsets[-1]-d) < abs(offsets[0]-d)


def integral(fun):
    return quad(fun, 0., np.inf, epsabs=1e-10, epsrel=1e-10, limit=200)[0]


def energy():
    # Traceless logarithms of a nontrivial centre element in thirds.
    logs = [v for v in product(range(-10, 11, 3), repeat=3) if sum(v) == 0]
    assert min(sum(i*i for i in v) for v in logs) == 6
    # BPST physical-space Coulomb integral by angular averaging and r >= s.
    def f(r):
        return 2/(1+r*r)**2

    def angular(t):
        radial = integral(lambda r: r*r*f(r)*f(t*r))
        return 4/np.pi*t*ellipk(4*t/(1+t)**2)/(1+t)*radial

    coulomb = quad(angular, 0., 1., epsabs=1e-9)[0]
    exact = 3*np.pi**2/32-np.pi
    close(coulomb-2*integral(f), exact, 5e-8)
    close(integral(lambda x: x**3*kv(1, x)**2), 2/3)
    close(integral(lambda x: x**5*kv(1, x)**2), 8/5)

    def U(k):
        return k*kv(1, k)

    for H in (.6, 2., 6.):
        finite = exact + integral(lambda k: (1-U(k))**2 * 2*np.exp(-2*k*H)
                                 / (-np.expm1(-2*k*H)))
        # Strip regulator with the pure half-space energy removed.
        def strip(k, eta):
            a = np.exp(-2*k*eta)
            b = np.exp(-2*k*H)
            return (1-U(k))**2*(a-np.exp(-2*k*(2*H-eta)))/(1-b)**2-a

        vals = [integral(lambda k: strip(k, eta)) for eta in (.001, .0005, .00025)]
        extrap = (vals[0]-6*vals[1]+8*vals[2])/3
        close(extrap, finite, 3e-8)
        print(f"BPST depth {H:g} finite {finite:.9f}, strip extrapolation {extrap:.9f}")
        for k in np.geomspace(.002, 100., 60):
            R = 1.+k**2*math.log(k*k)
            th = math.tanh(k*H)
            opt = 1/(1+k*R*th)
            val = k*R*opt
            close((1-opt)/th, val)
            close((1-U(k))**2/th+k*R*U(k)**2, val+(1/th+k*R)*(U(k)-opt)**2)
    # Test the critical p=2 sequence across two decades in width.
    def loss(d):
        return integral(lambda k: (-2*np.exp(-d*k)+np.exp(-2*d*k))/(1+k))
    close(loss(1e-5)-loss(1e-3), -math.log(100), 5e-4)
    # Independent integration of the dual loss in the moving-cutoff lower bound.
    for eps in (.003, .1, .4):
        B = .5
        loss2 = quad(lambda r: r*(1/max(r, eps)-1/B)**2,
                     0., B, points=[eps])[0]
        close(loss2, math.log(B/eps)-1+eps/B)
    # Analytic sign brackets in the local cubic wall model.
    correction_bound = integral(lambda k: k*k*2*math.exp(-2*k)/(-math.expm1(-2*k)))
    assert exact+correction_bound+2*integral(lambda r: r*f(r)**3) < 0
    dual_bound = 2*1.5**1.5+math.exp(3)*math.gamma(2.5)/2**2.5
    assert dual_bound < 8.5 and .5-(4/3)*(8.5/23) > 0
    print("centre length / power threshold / moving cutoff / sign brackets / contact square passed")


if __name__ == "__main__":
    response()
    tensor()
    pauli()
    energy()
    print("W17 microscopic checks passed")
