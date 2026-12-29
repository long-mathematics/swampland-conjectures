"""Stress and width variations of the longitudinal profile on an M5 probe."""
from itertools import permutations
import sympy as s


def check(q, p, t, a, length):
    # Frame z,u,curve1,curve2,angle with coordinate du direction oblique.
    # The length of its component orthogonal to the other four is H.
    H = s.Integer(length)
    A = s.Matrix.vstack(s.eye(2), s.zeros(3, 2)).row_join(
        s.Matrix.vstack(s.zeros(2, 3), s.eye(3)))
    A[1, 1] = H
    A[2:5, 1] = s.Matrix(t)
    g = A.T*A
    # Coord B = p vol_P + du wedge *_P(a+p t) + q dz wedge du wedge ds.
    b = {(2, 3, 4): p, (0, 1, 4): q}
    for k, (i, j) in enumerate(((3, 4), (2, 4), (2, 3))):
        b[1, i, j] = (-1)**k*(a[k]+p*t[k])
    upper = s.zeros(5)
    for i, j, k, l, m in permutations(range(5)):
        key = k, l, m
        if key not in b:
            continue
        z = i, j, k, l, m
        sign = (-1)**sum(x > y for r, x in enumerate(z) for y in z[r+1:])
        upper[i, j] += sign*b[key]/H
    det = (g+g*upper*g).det()
    expected = (1+p*p)*(H*H+q*q)+sum(x*x for x in a)+q*q*a[-1]**2/H**2
    assert det == expected


for n in range(1, 7):
    check(s.Rational((-1)**n, n), n, [2, 3, -n], [n, -1, n+3], n+1)

W, P, A, B, C = s.symbols("W P A B C", positive=True)
D0 = P+1/P
F = (1+P**2)*A+B
D2 = D0**2 + F/W**2 + C/(W**2+A)
assert s.simplify(W**2*D2-(W**2*D0**2+F+C*W**2/(W**2+A))) == 0
assert s.simplify(s.limit(W**2*(s.sqrt(D2)-D0), W, s.oo)-(F+C)/(2*D0)) == 0
lam = s.Symbol("lam", positive=True)
H2 = lam**2+A
D = s.sqrt((1+P**2)*(H2+1/P**2)+B+C/H2)
assert s.simplify((D*s.diff(D, lam)).subs(lam, 1)-(1+P**2-C/(1+A)**2)) == 0
assert s.simplify((1+P**2)/D0-P) == 0
print("Oblique determinant, longitudinal stress and axial dilation checks passed.")
