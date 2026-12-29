"""Exact coefficient checks for monomial.md, using SymPy."""
from sympy import symbols, cancel, expand, factor, Rational


def coefficients():
    a, l, x, y, r = symbols("a L X Y r")
    for j in range(1, 4):
        D = (1-a)**2-4*x*a**(j-1)
        E = (a-l)**2-4*y*l**(j-1)*a**(3-j)
        eq = expand(E-r*D)
        c, b, d = [eq.coeff(a, i) for i in range(3)]
        if j == 2:
            assert d == 1-r
            assert expand(c.subs(r, 1)) == l**2-1
            assert expand(b.subs({r: 1, l: 1})) == 4*(x-y)
            assert expand(b.subs({r: 1, l: -1})) == 4*(1+x+y)
        else:
            assert b == 2*(r-l)
            target = (1-l)/4 if j == 1 else (1-1/l)/4
            assert cancel(eq.subs({r: l, x: target, y: target})) == 0
            assert cancel(target**2*l**j - l*(1-l)**2/16) == 0
            assert all(factor(eq.subs(r, l).diff(s)) != 0 for s in (x, y))
        print("j =", j, "coefficient differences:", tuple(map(factor, (c, b, d))))
    v = symbols("v")
    L = v**3/(1+v**3)
    T3 = 16*(1+v**3)**3/v**3
    assert cancel(T3*L*(1-L)**2) == 16
    assert expand(((1-a)**2+4*a)-(1+a)**2) == 0
    assert expand((1-4*a)**2-1-16*a*(a-Rational(1, 2))) == 0


if __name__ == "__main__":
    coefficients()
