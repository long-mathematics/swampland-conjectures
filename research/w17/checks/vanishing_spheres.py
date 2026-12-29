"""Local charts, lens quotient, harmonic transfer and the two cyclic moments."""
from fractions import Fraction
from itertools import product
from math import gcd

import sympy as s

x = s.symbols("x:8")
u, v, w = s.symbols("u v w")
f = [u*(x[i]**2+x[i+4]**2)/2 + v*(x[i-1]*x[i+1]+x[i+3]*x[(i+5)%8])
     + w*x[i-2]*x[i+2] for i in range(4)]
even = [x[k] for k in (2, 4, 6)]
odd = [x[k] for k in (1, 3, 5, 7)]
at = {xi: int(i == 0) for i, xi in enumerate(x)}
assert s.Matrix(f).subs(at) == s.Matrix([u/2, 0, 0, 0])
assert s.Matrix(f[1:]).jacobian(even).subs(at) == s.diag(v, w, v)
assert s.Matrix(f).jacobian(odd).subs(at) == s.zeros(4)
assert all(f[0].diff(z).subs(at) == 0 for z in even)
assert s.hessian(f[0], odd).det() == v**4
a, b, c, d = s.symbols("a b c d", real=True)
real = dict(zip(odd, (a+s.I*b, c+s.I*d, c-s.I*d, a-s.I*b)))
assert s.expand(f[0].subs(real).subs({x[0]: 1, **dict.fromkeys(even, 0)})) == s.expand(
    u/2 + v*(a*a+b*b+c*c+d*d))
for j in range(1, 8):
    assert j % 8 and 3*j % 8
# Real sector with both coordinate spheres and both negative quadratic terms.
T = s.Matrix([[1, 2, 1], [1, 0, -1], [1, -2, 1]])
assert T*T == 4*s.eye(3)
t = s.Symbol("t", positive=True)
assert T*s.Matrix([t, -1, 2+t]) == s.Matrix([2*t, -2, 4+2*t])
# Verify Fourier transport of the quadratic span over Q[Z]/(Z^4+1).
Z = s.Symbol("Z")
z = [sum(x[i]*Z**((-i*j) % 8) for i in range(8)) for j in range(8)]
wx = s.Matrix([u, v, w])
def reduce_fourier(expr):
    return s.rem(s.expand(expr), Z**4+1, Z).expand()
for q in f:
    image = reduce_fourier(q.xreplace(dict(zip((u,v,w), T*wx))).xreplace(dict(zip(x,z))))
    coeff = [2*image.coeff(x[i], 2).coeff(u) for i in range(4)]
    assert reduce_fourier(image - sum(ci*fi for ci,fi in zip(coeff,f))) == 0
h, A, r = s.symbols("h A r")
first = (h+r*A)*A
second = (h+r*A)*(h-(1+r)*A)
def integrate(poly):
    return 16*(poly.expand().coeff(h,3)+poly.expand().coeff(h,2).coeff(A))
assert [integrate(e*q) for e in (first,second) for q in (h,A)] == [16,0,0,16]
assert s.expand(second - h**2 + h*A + r*(1+r)*A**2) == 0
assert Fraction(2*8, 16) == 1
units = (1, 3, 5, 7)
for l in units:
    # 2 I = 2 l/8. Test both choices of the division.
    assert {i for i in range(8) if (2*i-2*l) % 8 == 0} == {l, (l+4)%8}
    # All solutions for b = b_g(P) modulo 1 in sixteenths, 8b = 4l/8.
    for b in range(16):
        if (8*b-8*l) % 16:
            continue
        val = [i*b + i*(i-1)*l for i in range(8)]
        assert all((val[(i+2)%8]-2*val[(i+1)%8]+val[i])%16 == 2*l for i in range(8))
        assert gcd(2*l, 16) == 2
        # 8*val_i mod 16 factors through the moment i mod 8.
        assert all(8*(vi-i*b)%16 == 0 for i, vi in enumerate(val))
for l, ll in product(units, repeat=2):
    assert [(x,y) for x,y in product(range(8),repeat=2)
            if (l*x)%8 == (ll*y)%8 == 0] == [(0,0)]
print("Ordinary nodes, Fourier transport, lens weights, transfer and two independent moments passed.")
