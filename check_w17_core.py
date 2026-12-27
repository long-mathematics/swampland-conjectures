"""W17 core tests. Run with Python 3, SymPy, mpmath, and NumPy.
These are local identities and independent cross-checks, not a simulation of M-theory.
"""
from collections import Counter
from itertools import combinations, product
import mpmath as mp
import numpy as np
import sympy as s
from sympy.matrices.normalforms import smith_normal_form


def tensor():
    # Columns correspond to u(3u-x), A(3u-x), B(3u-x)
    # in the basis u^2,uA,uB,AB with x=2(A+B).
    relations = s.Matrix([[3, 0, 0], [-2, 3, 0], [-2, 0, 3], [0, -2, -2]])
    smith = smith_normal_form(relations, domain=s.ZZ)
    assert [abs(smith[i, i]) for i in range(3)] == [1, 1, 3]
    response = s.Matrix([[8, 6, 6, 9]])
    assert response*relations == s.zeros(1, 3)
    for v in product(range(3), repeat=4):
        assert (response*s.Matrix(v))[0] % 3 == (2*v[0]) % 3
    # A real order-three torsion element still exists. Its point restriction vanishes.
    z = s.Matrix([0, 1, -1, 0])
    assert 3*z == relations*s.Matrix([0, 1, -1])
    assert any(not x.is_integer for x in relations.gauss_jordan_solve(z)[0])
    extended = s.diag(relations, 3*s.eye(4))
    extras = smith_normal_form(extended, domain=s.ZZ)
    assert [abs(extras[i, i]) for i in range(7)] == [1, 1]+[3]*5
    # Normal form for the lifted translations on the two factor tori.
    def mul(g, h):
        cross = 2*(g[0]*h[1]+g[2]*h[3])
        return tuple((g[j]+h[j]) % 3 for j in range(4))+((g[4]+h[4]+cross) % 3,)
    group = list(product(range(3), repeat=5))
    basis = [tuple(int(i == j) for j in range(5)) for i in range(4)]
    centre = [g for g in group if all(mul(g, h) == mul(h, g) for h in basis)]
    assert len(centre) == 3 and all(not any(g[:4]) for g in centre)
    assert all(mul(mul(g, g), g) == (0,)*5 for g in group)
    print("Rotation probe: Smith factors 1,1,3. Torsion is invisible at the point.")


def moment():
    # u,v in the paper are the positive outer diagonal magnitudes.
    u, v, z = s.symbols('u v z', positive=True)
    xx, yy = 4*u**3/(u+v), 4*v**3/(u+v)
    M = s.Matrix([[2*z*u, s.sqrt(xx), 0],
                  [-z*z*s.sqrt(xx), 2*z*(v-u), s.sqrt(yy)],
                  [0, -z*z*s.sqrt(yy), -2*z*v]])
    assert s.simplify(M.det()) == 0 and s.simplify(s.trace(M*M)) == 0
    a, b = s.symbols('a b', positive=True)
    K = (a+b)**s.Rational(3, 2)/2  # a=x^(2/3), b=y^(2/3)
    R = [(2*r/3)*K.diff(r) for r in (a, b)]
    assert all(s.simplify(4*w**3/sum(R)-r**3) == 0 for w, r in zip(R, (a, b)))
    C = s.Matrix([[2, -1], [-1, 2]])
    assert sorted((2*C).eigenvals()) == [2, 6]
    print("Rotated moment, potential, and indicial masses OK")


def image():
    p, t, b, r = s.symbols('rho t b r', positive=True)
    R = s.sqrt(p*p+t*t)
    F = s.log(R+t)/2
    assert s.simplify(F.diff(p, 2)+F.diff(p)/p+F.diff(t, 2)) == 0
    assert s.simplify(F.diff(t)-1/(2*R)) == 0
    assert s.simplify(F.diff(p)-(1-t/R)/(2*p)) == 0
    # t=a-s and t'=2H-a-s. The difference cancels the wall normal derivative.
    f = -s.asinh(b/p)
    assert s.simplify(-f.diff(p, 2)-f.diff(p)/p-b/(b*b+p*p)**s.Rational(3, 2)) == 0
    assert s.integrate(p*b/(p*p+b*b)**s.Rational(3, 2), (p, 0, s.oo)) == 1
    # Regular image piece of Phi at the source
    assert s.simplify(-F.diff(t).subs({p: 0, t: 2*b})+1/(4*b)) == 0
    print("Harmonic image, flux normalization, and regular scalar sign OK")


def concentration():
    mp.mp.dps = 48
    def U(t):
        v = mp.root(t, 3)**2
        return v*mp.sqrt((1+v)/2)
    # Poisson average in radius and sigma kinetic energy in t. In the latter,
    # dt/dlog(rho)=t*(1-t^2)/(1+t^2), and dU/dt is the radial response.
    def field(y):
        R = mp.sqrt(1+y*y)
        return y*U(y/(R+1))/R**3

    def kinetic(t):
        return mp.diff(U, t)*(1-t*t)/(1+t*t)

    I = mp.quad(field, [0, 1, mp.inf])
    J = mp.quad(kinetic, [0, mp.mpf('0.5'), 1])
    assert abs(I-J) < mp.mpf('1e-30')
    assert abs(I-mp.mpf("0.624551774553209162530877938561204")) < mp.mpf('1e-32')
    print("Poisson and kinetic limits agree:", mp.nstr(I, 30))


def weights():
    # At a nonwinding pivot the D10 vector weights are measured in sixths.
    a = [3]+[-1]*9
    for sign in (1, -1):
        roots = [sign*(r*a[i]+t*a[j]) for i, j in combinations(range(10), 2)
                 for r, t in product((-1, 1), repeat=2)]
        spin = [sign*sum(x*y for x, y in zip(a, e))//2
                for e in product((-1, 1), repeat=10) if e.count(1) % 2 == 1]
        assert len(roots) == 180 and len(spin) == 512
        assert max(map(abs, roots)) == 4 and max(map(abs, spin)) == 6
    P = np.array([2, -1, -1])
    Q = np.array([2]*3+[-1]*6)
    for p, q in ((P, Q), (-P[::-1], -Q)):
        assert sum(p) == 0 and sum(q) == 0 and q@q == 18 and p@p == 6
        assert len(set(np.r_[p, q] % 3)) == 1
        assert abs(q[0]-p[1]) == 3
        assert abs(p[0]-p[-1]) == 3
    print("Minuscule weight bounds, centre pairing, and smoothing weight OK")


def square():
    # Pointwise gauge-covariant Bochner identity with an arbitrary Jacobian
    # for the complex adjoint field. Entries need not commute.
    rng = np.random.default_rng(513)
    def mat():
        return rng.standard_normal((3, 3))+1j*rng.standard_normal((3, 3))
    adj = lambda M: M.conj().T
    norm2 = lambda M: np.vdot(M, M).real
    for _ in range(60):
        X, X1, X2, B, Z = (mat() for _ in range(5))
        B = B+adj(B)
        C = (X@adj(X)-adj(X)@X)/2
        Y12, Y21 = Z-1j*(B@X-X@B), Z
        curl = (np.vdot(X1, X2)-np.vdot(X2, X1)+np.vdot(X, Y12-Y21)).imag/2
        kinetic = (norm2(X1)+norm2(X2))/2
        assert abs(kinetic-norm2(X1+1j*X2)/2-np.vdot(B, C).real-curl) < 1e-10
    print("Noncommuting square identity OK")


if __name__ == '__main__':
    tensor()
    moment()
    image()
    concentration()
    weights()
    square()
