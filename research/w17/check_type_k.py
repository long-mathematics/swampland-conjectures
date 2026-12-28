"""Selected arithmetic and differential checks for the type K example.

Run with Python 3 and SymPy. This checks neither the geometric existence
arguments nor the physical interpretation of the magnetic sector.
"""
from itertools import product

import sympy as sp


def check_surface():
    x, z = sp.symbols("x z")
    f = x**4 * z**4 + 1 + 2 * (x**4 + z**4) - 7 * x**2 * z**2
    assert sp.factor(x * f.diff(x) - z * f.diff(z)) == sp.factor(8 * (x**4 - z**4))
    r = sp.symbols("r")
    assert {sp.discriminant(r**2 + (4 + sign * 7) * r + 1, r)
            for sign in (-1, 1)} == {5, 117}
    values = set()
    for i, j in product(range(4), range(2)):
        s, t = sp.I**i, (-1)**j * sp.I**i
        values.add(s**2 * t**2 + 1 + 2 * (s**2 + t**2) - 7 * s * t)
    assert values == {-9, -1, 5, 13}
    print("Branch and free-involution checks passed.")


def check_group():
    group = list(product(range(4), range(2), range(2)))

    def multiply(g, h):
        i, j, k = g
        x, y, z = h
        return (i + (-1)**k * x) % 4, (j + y) % 2, (k + z) % 2

    def cocycle(g, h):
        return (-1)**(g[0] * h[1])

    for g, h, k in product(group, repeat=3):
        assert cocycle(g, h) * cocycle(multiply(g, h), k) == (
            cocycle(h, k) * cocycle(g, multiply(h, k)))
    a, c = (1, 0, 0), (0, 1, 0)
    assert multiply(a, c) == multiply(c, a)
    assert cocycle(a, c) == -cocycle(c, a)
    grid = set(product(range(4), range(2)))
    for i, j in grid:
        images = [((i - x) % 4, (j - y) % 2) for x, y in grid]
        assert set(images) == grid
        winding = (sum((i - x) // 4 for x, y in grid),
                   sum((j - y) // 2 for x, y in grid))
        assert winding == (2 * i - 6, 4 * j - 4)
        assert all(d % 2 == 0 for d in winding)
    print("Cocycle and all eight multisection winding checks passed.")


def check_fields():
    # The conformal exponent cancels the gradient square in the scalar equation.
    k = sp.Rational(22, 7)
    assert 14 * k == 44 and 14 / k == sp.Rational(49, 11)
    assert 1 - 6 / k == -sp.Rational(10, 11)
    r, a, t, d = sp.symbols("r a t d", positive=True)
    z = sp.symbols("z", real=True)
    speed = 1 - a**3 / r**3
    acceleration = speed * speed.diff(r)
    curvature = 12 * (1 - speed**2) / r**2 - 8 * acceleration / r
    assert sp.factor(curvature) == 12 * a**6 / r**8
    step = (1 - z / sp.sqrt(z**2 + t**2)) / 2
    kernel = t**2 / (2 * (z**2 + t**2)**sp.Rational(3, 2))
    barrier = (z**2 + t**2 * (1 + sp.log(d / t))) / d**2
    assert sp.simplify(step.diff(z) + kernel) == 0
    for u in (step, kernel, barrier):
        assert sp.simplify(u.diff(z, 2) + u.diff(t, 2) - u.diff(t) / t) == 0
    assert sp.integrate(sp.sin(t) / 2, (t, 0, sp.pi)) == 1
    print("Warp, radial curvature, endpoint kernel and barrier checks passed.")


if __name__ == "__main__":
    check_surface()
    check_group()
    check_fields()
