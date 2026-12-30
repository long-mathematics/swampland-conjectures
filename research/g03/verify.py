"""Exact normalization and spectrum checks plus numerical comparisons for G03."""
from fractions import Fraction as Q
from itertools import product
import mpmath as mp
import sympy as sy


def slopes():
    s, a, x, y, X, Y = sy.symbols("s a x y X Y", real=True)
    G = sy.eye(2)+sy.ones(2)/7
    R = sy.Matrix([s+a, s-a]).jacobian([s, a])
    C = sy.Matrix([x+y/2, 5*y/4-x/2]).jacobian([x, y])
    assert R.T*G*R == sy.diag(sy.Rational(18, 7), 2)
    assert C.inv().T*G*C.inv() == sy.diag(1, sy.Rational(4, 7))
    D = sy.Matrix([X-2*Y/7, X/2+5*Y/7]).jacobian([X, Y])
    assert D*C == sy.Matrix([[8, 1], [1, 8]])/7
    assert D*C*R == sy.Matrix([[9, 7], [9, -7]])/7
    h = sy.log(1+sy.exp(-2*X)/3)
    assert sy.simplify(sy.diff(X/2+h, X) - (sy.Rational(1, 2)-2/(1+3*sy.exp(2*X)))) == 0
    # Independent area calculation by intersections of boundary lines.
    u, v = D*sy.Matrix([X, Y])
    def triangle(lines, expected):
        vertices = []
        for i in range(3):
            sol = sy.solve([lines[j] for j in range(3) if j != i], (X, Y), dict=True)[0]
            vertices.append([sol[X], sol[Y], 1])
        area = abs(sy.Matrix(vertices).det())/sy.sqrt(7)
        assert sy.simplify(area-expected) == 0
        print("vertices", [row[:2] for row in vertices], "coefficient", area)
    triangle([X, u-1, v-1], 49*sy.sqrt(7)/60)
    triangle([X, u-1, Y+X/2], 7*sy.sqrt(7)/16)
    # The supergravity corner is split at x=y into two triangles.
    assert sy.simplify((sy.Rational(7, 8)*sy.Rational(7, 9))*3/sy.sqrt(7)-7*sy.sqrt(7)/24) == 0


def spectrum():
    # Exact rational evaluations for the enlarged envelope used in ClosedString.lean.
    total = 0
    for r in map(Q, ["71/100", "4/5", "1", "3/2", "10", "1000"]):
        b = 1/(2*r)
        assert b < r
        values = set()
        for n, w, k in product(range(51), range(17), range(3)):
            M = (n*b+w*r)**2+4*k
            if M:
                values.add(M)
            if n*w:
                values.add(M-2)
            total += 1
        assert min(values) == min(b, r-b)**2
    print("charge triples across radii", total)


def bisect(f, a, b):
    sign = f(b) > 0
    assert (f(a) > 0) != sign
    for _ in range(200):
        m = (a+b)/2
        if (f(m) > 0) == sign:
            b = m
        else:
            a = m
    return (a+b)/2


def areas(weak):
    # Direct quadrature inside the positive region, with the enhancement wall resolved.
    mp.mp.dps = 60
    q, root = mp.mpf, mp.sqrt(7)
    S, K = (q(4), q(0)) if weak else (q(21)/5, q(7)/5)
    D = q(7)/2
    x0 = mp.log(2)/2
    expected = 2/root*(D*mp.pi**2/24 - K*mp.polylog(2, -q(1)/3)/2)
    print("region", "weak" if weak else "tower", "limiting deficit", mp.nstr(expected, 13))
    for T in [12, 24, 48]:
        H = q(T)*(D+K)
        def f(x):
            return (H-S*x-D*max(0, -mp.log(mp.expm1(2*x)))
                    - K*mp.log1p(mp.exp(-2*x)/3))
        left = bisect(f, q(0), x0)
        right = bisect(f, x0, H/S+1)
        area = 2/root*(mp.quad(lambda u: mp.exp(u)*f(mp.exp(u)),
                               [mp.log(left), mp.log(x0)])+mp.quad(f, [x0, right]))
        deficit = H**2/(S*root)-area
        err = abs(deficit-expected)
        assert err < 10*mp.exp(-T)
        print(" T", T, "deficit error", mp.nstr(err, 7))


if __name__ == "__main__":
    slopes()
    spectrum()
    areas(True)
    areas(False)
