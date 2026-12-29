"""D07/D08. Exact identities and consistency tests on the tetraquadric.

The tests use the rescaled cubic F=e_3 and no floating point numbers.
Run with Python 3 and SymPy, with assertions enabled.
"""
from itertools import combinations

import sympy as s

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

x, y, z, w, T, l = s.symbols("x y z w T l")
X = s.Matrix([x, y, z, w])
I = s.eye(4)
L, D = I[:, 0], I[:, 1]
q = s.Matrix([[0, 0, 1, 1]])
H = s.ones(4, 1) / 2


def cubic(a):
    return sum(i*j*k for i, j, k in combinations(a, 3))


def gradient(f):
    return s.Matrix([f.diff(a) for a in X])


F = cubic(X)
G = gradient(F)
K = G.jacobian(X)


def at(p, a):
    return p.xreplace(dict(zip(X, a)))


def reflect(i):
    R = I.copy()
    R[:, i] = 2*s.ones(4, 1) - 3*I[:, i]
    return R


def wall():
    for i in range(4):
        R = reflect(i)
        assert R*R == I and R.det() == -1
        diff = (cubic(R*X)-F).expand()
        assert diff == -4*X[i]**3
        for p in [diff, gradient(diff), gradient(diff).jacobian(X)]:
            assert p.subs(X[i], 0) == 0*p
        # The derivative of the Hessian kills every wall tangent.
        N = gradient(diff).jacobian(X)
        for j in range(4):
            if i != j:
                assert N.diff(X[j]) == s.zeros(4)
    R, S = reflect(2), reflect(3)
    assert R*L == S*L == L and q*R == q*S == q
    # A parabolic group element stabilizes the data as well.
    B = R*S-I
    assert B**3 == s.zeros(4) and B**2 != s.zeros(4)


def comparison():
    R = reflect(3)
    assert q*H == q*R*H == s.eye(1)
    W = T**2*L + D + ((1-l)*H+l*R*H)/T**2
    assert (W[3]*T**2).expand() == (1-2*l)/2
    pieces = [cubic(W), cubic(R*W)]
    for j in range(3):
        assert s.cancel((pieces[0]-pieces[1]).diff(l, j).subs(l, s.Rational(1, 2))) == 0
    for f in pieces:
        # Normalized chord speed^2 = f'^2/(3 f^2) - f''/(2 f).
        a = s.Poly(((f-1)*T**6).expand(), T)
        assert a.degree() == 4
        n, d = s.cancel(f.diff(l)**2/(3*f**2) - f.diff(l, 2)/(2*f)).as_numer_denom()
        assert s.degree(n, T) <= s.degree(d, T)-2
        assert not s.LC(d, T).has(l)


def derivative_norm():
    # A homogeneous degree-zero extension of log(qt) + log(t^2 H).
    # On its differential, the radial correction in the inverse
    # Hessian of -log F/2 vanishes by Euler's identity.
    adj = K.adjugate()
    det = K.det()
    count = 0
    for A in (H, reflect(3)*H):
        h = G.dot(A)
        cov = q.T / q.dot(X) + K*A/h - G/F
        assert s.cancel(cov.dot(X)) == 0
        for a, b in ((1, 1), (2, 1), (3, 2), (7, 1)):
            for c in (s.Rational(1, 3), 1, 4):
                p = s.Matrix([T**a, T**b, 1, c])
                V = at(cov, p).applyfunc(s.cancel)
                value = s.cancel(-2*at(F, p)*V.dot(at(adj, p)*V)/at(det, p))
                n, d = value.as_numer_denom()
                # exp(u-2v) has order T^(-b) after normalizing volume.
                assert s.degree(n, T) <= s.degree(d, T)-b
                assert s.LC(n, T)*s.LC(d, T) >= 0
                count += 1
    return count


def rigid():
    half = s.Rational(1, 2)
    t0 = s.Matrix([s.Rational(7, 6), half, half, half])
    assert cubic(t0) == 1
    Q0 = at(G, t0).dot(L)/3
    t = t0/T + (T**2-1/T)*L/(3*Q0)
    dt = lambda u: u.diff(T)*T/s.sqrt(3)
    V = dt(t)
    assert s.cancel(cubic(t)) == 1
    Q = at(G, t).dot(L)/3
    assert s.cancel(Q-Q0/T**2) == 0
    assert s.cancel(dt(q.dot(t))/q.dot(t)) == -s.sqrt(3)/3
    assert s.cancel(-V.dot(at(K, t)*V)/2) == 1
    assert (at(K, t)*dt(V) + at(G, V)-at(G, t)).applyfunc(s.cancel) == s.zeros(4, 1)


if __name__ == "__main__":
    wall()
    print("Four wall cubics and tangent derivatives, two reflections fixing L and q.")
    comparison()
    print("Two chamber polynomials agree through order two, normalized chord speed O(T^-1).")
    count = derivative_norm()
    print(f"Cometric errors on {count} normalized families satisfy the degree bound.")
    rigid()
    print("Critical gradient ray has unit speed and exact rate, Euler equation verified.")
