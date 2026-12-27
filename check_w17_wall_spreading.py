"""Checks for the W17 Wilson-wall calculations. Python 3, SymPy and NumPy.

Symbolic and finite identities, then numerical checks with other representations.
No assertion here establishes the variational results or the physical spectrum.
"""
from collections import Counter
from itertools import combinations, product
from math import log, pi, sqrt
import numpy as np
import sympy as s


def character_checks():
    # Doubled root coordinates.
    roots = []
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            v = [0]*8
            v[i], v[j] = a, b
            roots.append(v)
    roots.extend(v for v in product((-1, 1), repeat=8) if sum(v) % 4 == 0)
    roots = np.array(roots, dtype=int)
    assert roots.shape == (240, 8)
    assert np.array_equal(roots.T@roots, 240*np.eye(8))  # index 60
    a = np.array([1, -1, 0, 0, 0, 0, 0, 0])
    b = np.array([0, 0, 1, 1, 2, 0, 0, 0])
    m = np.array([0, 0, 1, 0, 0, 1, 0, 0])
    electric = np.array([0, 0, 2, -1, 1, 0, 0, 0])
    assert m@m == 2 and m@a == 0 and m@b == 1 and m@electric == 2
    ab = roots@np.stack([a, b]).T
    assert not np.any(ab % 2)
    ab = ab//2 % 3
    assert len({tuple(x) for x in ab if x[1]}) == 6
    assert sum(1 for i, j in ab if i == 0 and j) == 90
    for i in (0, -1, 1):
        local = roots[(roots@(a+i*b)) % 6 == 0]
        if i == 0:
            assert len(local) == 126 and np.any(np.all(local == 2*m, axis=1))
            continue
        assert len(local) == 72
        assert np.array_equal(local.T@local, 72*np.eye(8))  # index 18
        # Direct A8 weight differences, compared with E8 roots in this centralizer.
        Q3 = [2]*3 + [-1]*6
        weights = Counter((x-y)//3 for j, x in enumerate(Q3)
                          for k, y in enumerate(Q3) if j != k)
        assert weights == Counter((local@m)//2) == {1: 18, -1: 18, 0: 36}
    # W24 comparison, both E8 blocks.
    S = np.array([[2,2,-2,2,2,0,2,2, 5,0,2,0,-3,-2,2,-2],
                  [-2,2,0,0,0,0,2,0, -2,2,2,0,2,-2,2,0],
                  [0,0,2,0,0,2,0,2, -2,0,0,2,-2,2,2,-2]])
    full = np.vstack([np.pad(roots, ((0, 0), (0, 8))),
                      np.pad(roots, ((0, 0), (8, 0)))])
    assert not np.any(full@S.T % 2)
    def residues(rows):
        return {tuple(x) for x in rows@S.T//2 % 3 if any(x[1:])}
    assert len(residues(full)) == 24
    assert residues(full)-residues(full[full.sum(axis=1) == 0]) == {(1,2,0),(2,1,0)}
    print("E8 indices, local roots, six RR and 24 (22 neutral) W24 characters checked")


def triangle_checks():
    # Exact Eisenstein coordinates j+k omega and integer colour j+k mod 3.
    def rotate(x):
        a, b = x
        return -b, a-b
    def conj(x):
        a, b = x
        return a-b, -b
    def add(x, y):
        return tuple(a+b for a, b in zip(x, y))
    def norm(x):
        a, b = x
        return a*a+b*b-a*b
    def colour(x):
        return sum(x) % 3
    p3 = (2, 1)
    assert rotate(p3) == (-1, 1) and rotate(conj(p3)) == (1, 2)
    reps = [(-2, -1), (1, -1), (1, 2)]  # maps multiplied by three
    assert [rotate(x) for x in reps] == reps[1:]+reps[:1]
    edges = {}
    for x in product(range(-4, 5), repeat=2):
        assert colour(rotate(x)) == colour(x) == colour(conj(x))
        for apex in ((1, 1), (0, -1)):
            tri = (x, add(x, (1, 0)), add(x, apex))
            assert sorted(map(colour, tri)) == [0, 1, 2]
            for a, b in combinations(tri, 2):
                assert norm((a[0]-b[0], a[1]-b[1])) == 1
                v = next(t for t in tri if t != a and t != b)
                edges.setdefault(tuple(sorted((a, b))), []).append(v)
    for (a, b), vs in edges.items():
        if len(vs) == 2:
            assert colour(vs[0]) == colour(vs[1])
            assert add(a, b) == add(*vs)  # reflected opposite vertices
    print("Fold, two fixed centres, multipliers and side reflections checked")


def curvature_checks():
    # Differentiate -i U dg g^{-1}/(U+h) symbolically, h = size squared.
    x = s.symbols("x:4", real=True)
    h = s.symbols("h", positive=True)
    z, w = x[0]+s.I*x[1], x[2]+s.I*x[3]
    M = s.Matrix([[z, w], [-s.conjugate(w), s.conjugate(z)]])
    V = sum(j*j for j in x)+h
    num = [-s.I*(M.diff(j)*M.H-j*s.eye(2)) for j in x]
    K = {}
    for i, j in combinations(range(4), 2):
        # Numerator of F_ij with denominator V^2.
        curl = num[j].diff(x[i])-num[i].diff(x[j])
        curv = (V*curl - 2*x[i]*num[j]+2*x[j]*num[i]
                - s.I*(num[i]*num[j]-num[j]*num[i]))
        assert (curv-h*curl).expand() == s.zeros(2)
        K[i, j] = curl
    assert K[0, 1] == K[2, 3] == 2*s.diag(1, -1)
    assert K[0, 2] == -K[1, 3] and K[0, 3] == K[1, 2]
    a, b, c, d = s.symbols("a b c d", real=True)
    J = s.diag(1, 1, s.Matrix([[a, b], [c, d]]))
    F = {(i, j): sum(((J[k,i]*J[l,j]-J[k,j]*J[l,i])*K[k,l]
                      for k,l in K), s.zeros(2)) for i,j in K}
    norm = sum(s.trace(t*t) for t in F.values())
    wedge = 2*s.trace(F[0,1]*F[2,3]-F[0,2]*F[1,3]+F[0,3]*F[1,2])
    W6 = 1+2*(a*a+b*b+c*c+d*d)+(a*d-b*c)**2
    assert s.expand(norm - 8*W6) == 0
    assert s.expand(wedge - 48*J.det()) == 0
    print("BPST curvature, gauge sign, arbitrary internal Jacobian and energy checked")


def radial_checks():
    t, h, r = s.symbols("t h r", positive=True)
    p = s.pi
    u = (t+2*h)/(4*p**2*(t+h)**2)
    q = 6*h*h/(p**2*(t+h)**4)
    assert s.cancel(4*t*u.diff(t, 2)+8*u.diff(t)+q) == 0
    assert s.cancel(2*h*u.diff(h) + h*h/(p**2*(t+h)**3)) == 0
    assert s.integrate(p**2*t*q, (t, 0, s.oo)) == 1
    assert s.integrate(p**2*t*t*q, (t, 0, s.oo)) == 2*h
    assert s.simplify(s.integrate(p**2*t*q*u, (t, 0, s.oo))-1/(5*p*p*h)) == 0
    assert s.simplify(s.integrate(p*q, (t, r, s.oo))-2*h*h/(p*(r+h)**3)) == 0
    theta = s.symbols("theta")
    k = s.simplify(432/p*s.integrate(s.cos(theta)**4, (theta, -p/3, p/3)))
    assert s.simplify(k-108-189*s.sqrt(3)/(2*p)) == 0
    assert 12e-6*12*16**3/pi < .19
    print(f"Free-space mass, second moment, self term and fold coefficient k={float(k):.9f}")


def image_checks():
    # Sum actual shifted minus unshifted lattice images with a symmetric cutoff.
    # Pairing plus and minus shifts cancels odd tails. No zeta evaluation is used.
    def shell(n):
        x = np.arange(-n, n+1, dtype=float)
        val = 0.
        for j in range(-n, n+1):
            a2 = (x-j/2)**2
            y = j*sqrt(3)/2
            r2 = a2+y*y
            if j == 0:
                r2[n] = np.inf
            val += np.sum(1/r2 - .5/(a2+(y+1/sqrt(3))**2)
                          - .5/(a2+(y-1/sqrt(3))**2))
        return val/(2*pi*pi)
    target = -sqrt(3)*log(3)/(2*pi)
    a, b = shell(160), shell(480)
    assert abs(b-target) < abs(a-target) < 4e-6 and abs(b-target) < 4e-7
    print(f"Green deficit: radius-index 160 {a:.10f}, 480 {b:.10f}, exact {target:.10f}")


def area_checks():
    # Gaussian area cubature over the triangle vs. independent radial integral.
    x, wt = np.polynomial.legendre.leggauss(108)
    u = (1+x)/2
    v = (1-u[:, None])*u[None, :]
    tau = .5+1j*sqrt(3)/2
    r2 = abs(u[:, None]+v*tau-(1+tau)/3)**2
    weight = wt[:, None]*wt[None, :]*(1-u[:, None])*sqrt(3)/8
    R2 = 1/(12*np.cos(pi*x/3)**2)
    prev = 2
    for rho in (.06, .125, .25, .5, 1, 2, 8):
        h = rho*rho
        dens = 4/pi*weight*h*h/(h+r2)**3
        y = dens.sum()
        d = (dens*(4-6*h/(h+r2))).sum()
        assert abs(y-(2-np.sum(wt*h*h/(h+R2)**2))) < 2.e-10
        assert abs(d+4*np.sum(wt*R2*h*h/(h+R2)**3)) < 3.e-10
        assert d <= -8/12*h*h/(h+1/3)**3 and 0 < y < prev
        prev = y
        print(f"size={rho:6g} Y0={y:.9f} dY0/dlog(size)={d:.9f}")


def cap_checks():
    # Directly integrate the three terms of the slice bound from 1 to infinity.
    t, ell = s.symbols("t ell", positive=True)
    l = t**s.Rational(3, 4)
    costs = [s.integrate(term, (t, 1, s.oo))
             for term in (l**-2, (l.diff(t)/l)**2, l*l/t**4)]
    assert costs == [2, s.Rational(9, 16), s.Rational(2, 3)]
    # A shrinking perturbation in the point-source test.
    a2 = ell**s.Rational(3, 2)
    assert s.limit(a2/ell, ell, 0) == 0 and s.limit(a2/ell**2, ell, 0) == s.oo
    # The cap gauge and the source test use different domains.
    # Check the pullback of the Dirac curvature outside either cap.
    r = s.symbols("r", positive=True)
    u = (1+t/s.sqrt(t*t+r*r))/2
    norm = (u.diff(t)**2+u.diff(r)**2)/r**2
    assert not s.simplify(norm-1/(4*(t*t+r*r)**2))
    print("Dirac exterior, integrable widening costs and point-source scaling checked")


if __name__ == "__main__":
    character_checks()
    triangle_checks()
    curvature_checks()
    radial_checks()
    image_checks()
    area_checks()
    cap_checks()
