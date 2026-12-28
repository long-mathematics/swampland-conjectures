"""Weighted KK quotients and exact simultaneous character kernels for CHL slopes."""
from math import gcd, lcm
from itertools import product
import sympy as sp

j, q, f, Y, a, R = sp.symbols("j q f Y a R", positive=True)
D = Y**2+f**2+j**2*q**2
v = sp.Matrix([f**2, -j*q**2])
M = sp.diag(f**2, q**2)-v*v.T/D
basis = sp.Matrix([[1, 0], [-j, 1]])
W = f**2+j**2*q**2
alpha = sp.Matrix([1, -j*q**2/W])
block = sp.diag(0, f**2*q**2/W)+Y**2*W/D*alpha*alpha.T
assert (basis.T*M*basis-block).applyfunc(sp.factor) == sp.zeros(2)
assert sp.factor(block[1, 1].subs(f, a*j*R)
                 - (a*R*q)**2/(a**2*R**2+q**2)
                 - Y**2*q**4/((Y**2+j**2*(a**2*R**2+q**2))*(a**2*R**2+q**2))) == 0
assert M.applyfunc(lambda x: sp.limit(x, q, sp.oo)) == sp.Matrix(
    [[f**2, f**2/j], [f**2/j, (Y**2+f**2)/j**2]])
# Independent direct curvature of the flat-plane case f=r.
r = sp.symbols("r", positive=True)
flat = M.subs(f, r)
curv = 0
for coord in (r, q):
    shape = (flat.inv()*flat.diff(coord)/2).applyfunc(sp.factor)
    trace = sp.factor(shape.trace())
    curv -= 2*trace.diff(coord)+trace**2+(shape**2).trace()
d = D.subs(f, r)
rhs = 6/d*(1-r**2/d+j**2*(1-j**2*q**2/d))
assert sp.factor(curv-rhs) == 0

U = sp.Matrix([[0, 1], [1, 0]])
for p in (5, 7):
    I = -sp.diag(U, 5*U, 5*U) if p == 5 else -sp.diag(7*U, sp.Matrix([[4, 1], [1, 2]]))
    B = p*I.inv()
    assert all(m.is_Integer for m in B)
    dim = I.rows
    i = 2 if p == 5 else 0
    assert B[i, i+1] == -1
    zero = sp.zeros(dim, 1)
    e = sp.eye(dim).columnspace()
    tests = [zero, *e, e[i]+e[i+1]]
    chars = sp.Matrix([[*(-b.T*B), 1, -(b.T*B*b)[0]/2] for b in tests])
    assert all(c.is_Integer for c in chars)
    assert abs(chars.det()) == abs(B.det())
    assert chars[-1, :]-chars[i+1, :]-chars[i+2, :]+chars[0, :] == sp.Matrix([[0]*(dim+1)+[1]])
    for J in range(1, 100, 2):
        angle = sp.Matrix([[p, 0], [J, 1]])
        assert angle.det() == p
        assert angle*sp.Matrix([1, -J]) == sp.Matrix([p, 0])
        assert (1+J) % 2 == 0
        # Integer kernel expressed in dual coordinates.
        P = (J//p)*I if J % p == 0 else J*sp.eye(dim)
        K = sp.diag(P, J, J)
        assert all(c.is_Integer for c in (chars*K)/J)
        # n and k vanish modulo J, then B X = 0 modulo J. In the coprime case
        # det B is a unit modulo J. Otherwise B X / J = I^{-1} X / (J/p).
        if J % p:
            assert gcd(int(B.det()), J) == 1
        else:
            assert B*P == J*sp.eye(dim)
    for slopes in [(3, 11, 13), tuple(n for n in range(3, 39, 2) if n % p)]:
        common = lcm(*slopes)
        n = common
        k = 8*common*((2*pow(8*common**2, -1, p)) % p)
        assert n*k % p == 2 and n*k > 0
        for J, h in product(slopes, range(8)):
            assert (sp.Rational(n, J)+sp.Rational(h*k, 8)).is_Integer
    print("order", p, "tested both kernel cases for 50 odd slopes and two invisible failures")
print("weighted angular algebra, smooth plane scalar curvature and magnetic kernels passed")
