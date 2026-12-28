"""Exact tests for the exterior Gaussian current. Python 3.10+ and SymPy."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as multisets, product

import sympy as S

weights = [(F(i, 2), w) for i, w in zip(range(-2, 3), (1, -4, 6, -4, 1))]


def regular(f, b):
    total = 0
    for s, w in weights:
        x = (f + s*(b-1)) % 1
        total += w*(x*(x-F(1, 2))*(x-1)/3 - s*b*(x*x-x+F(1, 6)))
    return total


def change(xi, s, b):
    assert 0 < abs(xi) < b
    return abs(xi)*(xi-2*s*b)


def check_domains():
    for numerator, opening in product(range(1, 20), range(1, 41)):
        f, b = F(numerator, 40), F(opening, 40)
        u = 1-2*f
        def pp(x):
            return max(x*x-b*b, 0)
        j = regular(f, b)
        assert j == pp(1-f)-pp(u)-pp(f)
        assert (j > 0) == (f < 1-b)
        assert j == -regular(1-f, b)
        if f < b:
            j += change(f-b, -1, b)
        if 1-f < b:
            j += change(f-1+b, 1, b)
        assert j == u-pp(u) > 0
        plus = minus = 0
        if u < b:
            plus = -change((b-u)/2, F(1, 2), b)
            minus = -change(-(b+u)/2, F(-1, 2), b)
            assert plus == -minus == (b*b-u*u)/4
        assert j+4*plus == u-u*u+b*b
        if 1-f < b:
            assert j+2*plus+2*minus+change(f, 0, b)+change(f-1, 0, b) == 0
    print("Regular kernels, vector derivatives and alternate matter branches checked.")


def images(n, k):
    # Trace over all nonidentity n-th roots, including the imprimitive ones.
    z = S.Symbol("z")
    modulus = S.Poly(sum(z**i for i in range(n)), z, domain=S.QQ)
    def poly(expr):
        return S.Poly(expr, z, domain=S.QQ) % modulus
    c = (z+z**(n-1))/2
    inv = S.invert(poly(z-z**(n-1)), modulus)
    value = poly(4*(2-3*c+c**3))
    value = value*poly(z**(2*k)-z**(n-2*k)) % modulus
    for _ in range(3):
        value = value*inv % modulus
    return n*value.nth(0)-value.eval(1)


def table(n, a=1):
    vals = [0]*n
    for k in range(1, (n+1)//2):
        vals[k] = 2*k*(n-2*k)+a
        vals[-k] = -vals[k]
    return vals


def check_images():
    for n in range(3, 18, 2):
        for k in range(1, (n+1)//2):
            via_modes = regular(F(k, n), F(1, n))*n**3
            assert via_modes == images(n, k) == n*table(n)[k]
    print("Image traces through order 17 agree. Order 7 gives",
          [images(7, k) for k in range(1, 4)])


def force(x, vals, d_type):
    n = len(vals)
    return tuple(sum(vals[(a-b) % n]+d_type*vals[(a+b) % n]
                     for j, b in enumerate(x) if i != j) for i, a in enumerate(x))


def expected(x, n, d_type):
    colors = sorted(set(x))
    if len(colors) == 1 and colors[0] == 0:
        return True
    if d_type:
        return x == (0, n//3, n//3, n//3) and n % 3 == 0
    return len(colors) == len(x) and all(len(x)*t == n*i for i, t in enumerate(x))


def check_roots():
    for n in range(3, 26, 2):
        vals = table(n)
        for r in range(1, 5):
            for tail in multisets(range(n), r):
                x = (0,)+tail
                assert (not any(force(x, vals, False))) == expected(x, n, False)
        for x in multisets(range(n//2+1), 4):
            assert (not any(force(x, vals, True))) == expected(x, n, True)
    # Even order and a balanced prescription for half-turns.
    x = (0, 2, 7, 9)
    assert not any(force(x, table(14), False))
    assert table(14)[2] != 0 and table(14)[7] == 0
    print("Odd-order root classifications through 25 and even-order exception checked.")


def check_narrow():
    # Independent test on every labelled tuple. Vary the opening continuously,
    # obtaining a vector affine in a = 49*b**2. At a=0 there is a spurious zero.
    counts = []
    for d_type, r in [(False, i) for i in range(1, 5)]+[(True, 4)]:
        count = 0
        for labels in product(range(7), repeat=r):
            if not any(labels):
                continue
            x = labels if d_type else (0,)+labels
            u, v = (force(x, table(7, a), d_type) for a in (0, 1))
            count += 1
            if any(i == j != 0 for i, j in zip(u, v)):
                continue
            candidates = {F(i, i-j) for i, j in zip(u, v) if i != j}
            assert candidates and (len(candidates) > 1 or next(iter(candidates)) <= 0)
        counts.append(count)
    assert not any(force((0, 0, 2, 4, 4), table(7, 0), False))
    print("Narrow cones at order 7, nontrivial tuples checked", counts)


def check_chambers():
    n, a, c, d = S.symbols("n a c d")
    def k(x):
        return 2*x*(n-2*x)+1
    ax = (n-2*c-d)/2
    p = k(ax)-k(2*c+d)-k(c)-k(c+d)
    q = k(d)+k(c+d)-k(c)-k(ax+c)
    assert S.expand(q+d*(8*c+7*d-3*n)) == 0
    assert S.expand(p.subs(n, (8*c+7*d)/3)-2*(2*c*c-c*d-1)) == 0
    q = k(a)-k(a+2*d)-k(2*d)-k(d)
    assert S.expand(q-2*(d*(8*a+18*d-5*n)-1)) == 0


if __name__ == "__main__":
    check_domains()
    check_images()
    check_chambers()
    check_roots()
    check_narrow()
