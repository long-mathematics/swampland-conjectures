"""Checks for the W17 magnetic matching, boundary response, slab and tensor notes.

Run with Python 3, numpy, scipy and sympy. No external data or network needed.
The tests check identities and limits in the specified models.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import math

import numpy as np
from numpy.testing import assert_allclose as close
from scipy.integrate import quad
from scipy.special import digamma
import sympy as sp

rng = np.random.default_rng(170327)


def invsqrt(a):
    values, vectors = np.linalg.eigh(a)
    assert min(values) > 0
    return (vectors / np.sqrt(values)) @ vectors.T


def scalar_product(a):
    return a @ a


def coset():
    # Check the full block and minimize its quadratic form directly.
    for m, norm in product([1, 2, 3, 8], [0, .16, .74, .98]):
        for _ in range(10):
            x = rng.normal(size=(m, 3))
            x *= norm / np.linalg.norm(x, 2)
            n = np.eye(m) - x @ x.T
            mat = np.eye(3) - x.T @ x
            a, b = invsqrt(n), invsqrt(mat)
            boost = np.block([[a, x @ b], [x.T @ a, b]])
            metric = np.diag([1]*m + [-1]*3)
            close(boost.T @ metric @ boost, metric, atol=1e-11)
            kinetic = boost.T @ boost
            close(kinetic @ metric @ kinetic, metric, atol=1e-10)
            h = rng.normal(size=m)
            beta, z = rng.normal(size=(2, 3))
            v = x.T @ (h + x @ beta)
            target = h @ h + 4*h @ x @ beta + 2*scalar_product(x @ beta)
            kbb = kinetic[m:, m:] - np.eye(3)
            optimum = np.linalg.solve(2*np.eye(3)+kbb,
                                      -(kinetic[m:, :m] @ h + kbb @ beta))
            close(optimum, -v, atol=1e-11)
            for change in [z, optimum, np.zeros(3)]:
                p = np.r_[h, beta+change]
                value = 2*(change @ change)+p @ kinetic @ p-scalar_product(beta+change)
                close(value, target+2*(change+v) @ np.linalg.solve(mat, change+v),
                      atol=2e-10)
            close(boost @ np.r_[h, beta+optimum],
                  np.r_[n @ a @ (h+x @ beta), mat @ b @ beta], atol=1e-11)
    print("160 coset and direct constrained matrix minimizations passed")


def contract(form, v):
    result = Counter()
    for indices, value in form.items():
        for j, axis in enumerate(indices):
            result[indices[:j]+indices[j+1:]] += (-1)**j * value * int(v[axis])
    return result


def dot_form(a, b):
    return sum(value*b[index] for index, value in a.items())


def closed_forms():
    omega = [{(0, 1): 1, (2, 3): 1}, {(0, 2): 1, (1, 3): -1},
             {(0, 3): 1, (1, 2): 1}]
    for _ in range(100):
        k = rng.integers(-6, 7, size=4)
        q, j = rng.integers(-8, 9, size=(2, 3))
        basis = [contract(a, k) for a in omega]
        assert all(dot_form(u, v) == (k @ k if u is v else 0)
                   for u in basis for v in basis)
        star = {(0, 1): int(j[2]), (0, 2): -int(j[1]), (1, 2): int(j[0])}
        for om in omega:
            source = {s+(i+3, l+3): t*f for s, t in star.items()
                      for (i, l), f in om.items()}
            c = contract(source, np.r_[q, k])
            assert dot_form(c, c) == ((k @ k + q @ q)*(j @ j)
                                       + scalar_product(np.cross(q, j))-(q @ j)**2)
    print("Triplet compression and seven-dimensional tangential symbol passed")


def polarizations():
    # Realification of i times a Hermitian traceless 3 by 3 matrix.
    def primitive():
        a, b = rng.integers(-4, 5, size=(2, 3, 3))
        sym, skew = a+a.T, b-b.T
        sym[0, 0] -= np.trace(sym)
        return np.block([[-skew, -sym], [sym, -skew]])

    def t8(f):
        m = f @ f
        return 4*np.trace(m @ m)-np.trace(m)**2

    for _ in range(16):
        forms = [primitive() for _ in range(4)]
        assert all(t8(sum(t*f for t, f in zip(signs, forms))) == 0
                   for signs in product([-1, 1], repeat=4))
    a, b, c = sp.symbols("a b c")
    poly = 2*(a**4+b**4+c**4)-(a*a+b*b+c*c)**2
    assert all(sp.expand((sp.diff(poly, x)-8*a*b*c).subs(c, -a-b)) == 0
               for x in [a, b, c])
    print("Primitive (1,1) quartic, polarizations and trace derivative passed")


def anomaly():
    pc = [F(i, 3) for i in (1, 1, -2)]
    p9 = [F(i, 3) for i in ([2]*3+[-1]*6)]
    p7 = [F(i, 3) for i in (2, -1, -1)]
    hyp = [i+j for i in pc for j in p9+p7]
    adj = [i-j for i in pc for j in pc]
    adj.remove(0)
    assert Counter(hyp) == Counter({1: 8, -1: 8, 0: 20})
    assert Counter(adj) == Counter({1: 2, -1: 2, 0: 4})
    u, p, r, v, h, f, h2, h4, C, c2 = sp.symbols("u p r v h f h2 h4 C c2")
    x4 = (f-h2)/2+p/4+3*r*r
    flav = sp.expand(3*h4/24+f*h2/4-3*p*h2/48
                     + (x4**2-x4.subs(h2, 0)**2)/2)
    expected = (h4+h2**2)/8-3*p*h2/16-3*r*r*h2/2
    assert sp.expand(flav-expected) == 0
    mixed = 24*flav.subs({h2: -2*c2, r*r: -C}).expand().coeff(c2)
    assert (mixed.coeff(p), mixed.coeff(C)) == (9, -72)
    tau = 2*(mixed.coeff(p)-mixed.coeff(C))
    assert tau == 162
    assert 24*tau/1536 == sp.Rational(81, 32)
    spec = {f: sum(t*t for t in pc)*u**2, h2: sum(t*t for t in p9+p7)*u**2,
            h4: sum(t**4 for t in p9+p7)*u**4}
    spec_x = x4.subs(spec)
    assert sp.expand(spec_x+u**2-p/4-3*r*r) == 0
    # Independent weight sum, including the doubly weighted R doublet of the vector.
    def index(z):
        return z**4/24-p*z**2/48
    one = sum(index(t*u) for t in hyp) - sum(
        index(t*u+s*r)/2 for t in adj for s in [-1, 1])
    combined = one+spec_x**2/2
    circle = sp.expand(combined-combined.subs(u, 0))
    assert sp.expand(circle-flav.subs(spec)) == 0
    assert sp.expand(circle.subs(u, v+h)).coeff(h) == 4*v**3-p*v-8*r**2*v
    assert sp.expand(spec_x.subs(u, v+h)).coeff(h) == -2*v
    print("Weight sum, tensor square, tau = 162 and unit-flux descent passed")
    return pc, p9, p7


def stabilizer():
    pc, p9, p7 = anomaly()

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    def weights(w):
        return tuple(k-F(1, 3) for k in w)

    def triples(distinguished):
        for i, j in product(range(3), repeat=2):
            triple = (i, j, 1-i-j)
            residues = [t % 3 for t in triple]
            r = Counter(residues).most_common(1)[0][0]
            assert residues.count(r) == 2 and (r+1) % 3 in residues
            yield weights(triple), r, int(residues[distinguished] != r)

    for d0 in range(3):
        q9 = weights([3-8*d0]+[d0]*8)
        valid = 0
        for (minus_c, rc, dc), (q7, r7, d7) in product(triples(2), triples(0)):
            qc = tuple(-v for v in minus_c)
            q = (dot(qc, qc)-dot(q9, q9)-dot(q7, q7))/2
            b = dot(pc, qc)-dot(p9, q9)-dot(p7, q7)
            assert q.denominator == b.denominator == 1
            assert (q-rc+r7+1) % 3 == 0 and (b-rc+r7-dc+d7-1) % 3 == 0
            ok = q % 3 == b % 3 == 0
            assert ok == ((rc-r7) % 3 == 1 and dc == 1 and d7 == 0)
            if ok:
                valid += 1
                assert (q7[1]-q7[2]) % 3 != 0
        assert valid == 6
    # Normalized bar boundary of sum_i [1|i|1] and a cup beta(a).
    chain = Counter()
    pairing = 0
    for i in range(3):
        for s, face in [(1, (i, 1)), (-1, ((1+i) % 3, 1)),
                        (1, (1, (i+1) % 3)), (-1, (1, i))]:
            if 0 not in face:
                chain[face] += s
        pairing += (i+1)//3
    assert not any(chain.values()) and pairing == 1
    print("3 choices of nine-block lift, 6/81 simultaneous zeros each, 0 fix E23")
    print("Cyclic bar cycle and mixed lens pairing passed")


def ward():
    for width, mu in product([.04, .7, 2], [.23, 2.8]):
        result = quad(lambda k: k**3*math.exp(-width*k)*math.log((k/mu)**2),
                      0, np.inf, epsabs=1e-10)[0]
        close(result, 12*(digamma(4)-math.log(mu*width))/width**4, rtol=1e-9)
    print("Independent radial moment integrations passed")


def slab():
    # H=1. Compare the exact transfer formula to the source jump computed
    # from two independent homogeneous Robin/Neumann solutions.
    def response(k):
        return .03+.1*k*k*math.log(k*k+2)

    def transfer(k, ell):
        x = math.exp(-2*k)
        return (math.exp(-ell*k)+math.exp(-(2-ell)*k))/(1+x+k*response(k)*(1-x))

    for ell in [.02, .25, .79]:
        assert transfer(0, ell) == 1
        for k in [.001, .15, 1, 5, 12]:
            a = 1-ell
            left = [math.cosh(k*a), k*math.sinh(k*a)]
            right = [response(k)*math.cosh(k*ell)+math.sinh(k*ell)/k,
                     -k*response(k)*math.sinh(k*ell)-math.cosh(k*ell)]
            coeff = np.linalg.solve(np.column_stack([left, -np.array(right)]), [0, 1])
            close(coeff[1], transfer(k, ell), atol=1e-12)
    # Subtract the direct term 1/(2k) from the diagonal Green function.
    # The remaining expression uses only decaying exponentials.
    def image(k, ell):
        x = math.exp(-2*k)
        t = k*response(k)
        return .5*((t-1)*math.exp(-2*k*ell)+(t+1)*math.exp(-2*k*(1-ell))
                   +2*(t-1)*x)/(1+x+t*(1-x))

    def integral(fun):
        return quad(fun, 0, np.inf, epsabs=1e-9, epsrel=1e-9, limit=500)[0]

    bound = integral(lambda k: k*transfer(k, 0))
    print("Width, B(0)/P, width times wall scalar and regular image (linear model)")
    for ell in [.01, .001, .0001]:
        flux = integral(lambda k: k*transfer(k, ell))
        # Change variables and separate off the known high frequency terms.
        phi = 1+ell*integral(lambda k: k*response(k)*transfer(k, ell)-math.exp(-ell*k))
        reg = .25+ell*integral(lambda k: image(k, ell)-.5*math.exp(-2*k*ell))
        assert 0 < flux < bound
        print(f"{ell:.4g}  {flux:.8f}  {phi:.8f}  {reg:.8f}")
    close([flux, phi, reg], [bound, 1, .25], rtol=.002)
    wall_finite = (phi-1)/ell
    image_finite = (reg-.25)/ell
    limit = integral(lambda k: k*response(k)*transfer(k, 0)-1)
    print("Finite wall, image and contact parts", wall_finite, image_finite, limit)
    close([wall_finite, image_finite], limit, rtol=.002)
    # Thresholds of the positive and signed unshifted cases.
    x = sp.symbols("x", positive=True)
    for power in [1, 2]:
        z = sp.exp(-sp.Rational(1, power))
        fn = x**power*sp.log(x)
        assert sp.diff(fn, x).subs(x, z).simplify() == 0
        assert (fn.subs(x, z)+1/(power*sp.E)).simplify() == 0
    # Check the lift derivative and the boundary hemisphere charge.
    t, rho = sp.symbols("t rho", positive=True)
    dist = sp.sqrt(t*t+rho*rho)
    assert sp.simplify(sp.diff(sp.log(t+dist), t)-1/dist) == 0
    for radius in [.01, .4, 2]:
        half_flux = quad(lambda angle: 2*math.pi*radius**2*math.sin(angle)/radius**2,
                         0, math.pi/2)[0]
        close(half_flux, 2*math.pi)
    # Directional derivative of boundary part of (6) in an independent
    # discrete Fourier basis. The reference flux has the same total charge.
    k = np.arange(9, dtype=float)
    k2 = k*k
    L = .1*np.log(k2+2)
    r0 = .03
    a, v, w, direction = rng.normal(size=(4, len(k)))
    b_ref = 1+k2*w

    def energy(u):
        return (.5*L @ (1+k2*(a+u))**2+.5*r0*k2 @ (a+u-w)**2
                + r0*b_ref @ u)

    fd = (energy(v+1e-4*direction)-energy(v-1e-4*direction))/2e-4
    close(fd, direction @ ((r0+k2*L)*(1+k2*(a+v))), rtol=1e-8)
    print("Slab jump, regular image sign and subtracted boundary variation passed")


if __name__ == "__main__":
    coset()
    closed_forms()
    polarizations()
    stabilizer()
    ward()
    slab()
