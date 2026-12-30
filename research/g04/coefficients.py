"""Exact small examples for leading.md. Run with SymPy in this directory."""
from itertools import combinations_with_replacement, permutations
import sympy as s
from verify import fast_exponent

x, y, z, w = vs = s.symbols("x y z w")


def ambient(dims, equations):
    """Integrate the ambient hyperplane cubic against the fundamental class."""
    n = len(dims)
    assert sum(dims) - len(equations) == 3
    classes = s.symbols("H0:" + str(n))
    assert tuple(map(sum, zip(*equations))) == tuple(d+1 for d in dims)
    cycle = s.Poly(s.prod(sum(h*c for h, c in zip(classes, e))
                         for e in equations), *classes)
    out = 0
    for term in combinations_with_replacement(range(n), 3):
        a = tuple(term.count(i) for i in range(n))
        b = tuple(d-m for d, m in zip(dims, a))
        if min(b) >= 0:
            out += cycle.coeff_monomial(b)*s.prod(v**m/s.factorial(m)
                                                  for v, m in zip(vs, a))
    return s.expand(out)


def volume(B):
    """Length or area of a finite-volume Lorentz simplex in dimension at most 2."""
    n = B.rows
    assert n <= 3 and B.rank() == n
    assert all(b >= 0 for b in B) and B.det()*(-1)**(n-1) > 0
    if n == 1:
        return 1
    if n == 2:
        assert B[0, 0]*B[1, 1] > 0
        return s.acosh(B[0, 1]/s.sqrt(B[0, 0]*B[1, 1]))
    result = s.pi
    for i in range(3):
        if B[i, i] == 0:
            continue
        j, k = (u for u in range(3) if u != i)
        c = B[i, j]*B[i, k] - B[i, i]*B[j, k]
        m = s.prod(B[i, t]**2-B[i, i]*B[t, t] for t in (j, k))
        result -= s.acos(c/s.sqrt(m))
    return s.simplify(result)


def count(F, variables):
    """Return exponent, highest coefficient and contributing roles or orders."""
    d = fast_exponent(F, variables)
    if d == 0:
        return 0, None, []
    if d == 2:
        sectors = []
        for a, b, c in permutations(variables):
            if (s.degree(F, a) == 1 and not F.subs(c, 0)
                    and s.Poly(F, a, b, c).coeff_monomial((1, 1, 1))):
                sectors.append(str(a)+str(b)+str(c))
        assert sectors
        return 2, len(sectors)*s.pi/6, sorted(sectors)
    roles, total = [], 0
    for a in variables:
        rest = [v for v in variables if v != a]
        B = s.hessian(s.diff(F, a).subs(a, 0), rest)/2
        if not B.det():
            continue
        for name, test in (("first", s.degree(F, a) == 1), ("last", F.subs(a, 0) == 0)):
            if test:
                roles.append(f"{name} {a}")
                total += volume(B)
    assert total > 0
    return 1, total, roles


def check(name, F, variables, expected):
    d, leading, data = count(F, variables)
    assert expected == (d, leading), (name, d, leading)
    print(name, d, leading, data)


def tests():
    abc = vs[:3]
    tetra = ambient([1]*4, [[2]*4])
    c7870 = ambient([1, 2, 2], [[0, 1, 1], [2, 2, 2]])
    c7857 = ambient([1, 1, 2, 2], [[1, 1, 1, 3], [1, 0, 1, 0], [0, 1, 1, 0]])
    c4756 = ambient([2, 2, 2, 3], [[2, 1, 0, 0], [1, 0, 1, 0]]
                    + 2*[[0, 1, 0, 1]] + 2*[[0, 0, 1, 1]])
    assert tetra == 2*(x*y*z+x*y*w+x*z*w+y*z*w)
    assert c7870 == s.expand(x*(y**2+4*y*z+z**2) + y*z*(y+z))
    assert c7857 == s.expand(w*(3*x*y+3*x*z+3*y*z+3*z**2/2)
                             + w**2*(x+y+3*z/2))
    print("4756 cubic", c4756)
    kmv = 8*x**3+9*x**2*y+3*x*y**2+6*x**2*z+6*x*y*z
    second = s.expand((kmv-z**3).subs({x: x+z, y: y+z, z: -z}, simultaneous=True))
    check("Bicubic", x*y*(x+y), vs[:2], (1, 2))
    check("STU", x*y*z, abc, (2, s.pi))
    check("KMV I", kmv, abc, (2, s.pi/6))
    check("KMV II", second, abc, (0, None))
    check("Tetraquadric", tetra, vs, (1, 4*s.pi))
    check("CICY 7870", c7870, abc, (1, s.acosh(2)))
    check("CICY 7857", c7857, vs, (1, s.pi/2))
    check("CICY 4756", c4756, vs, (0, None))
    rates = tail(c4756, vs)
    assert rates == {"x": 2, "y": 2, "z": 2}
    assert tail(second, abc) == {"y": 2}
    assert tail((x+y)*(x+2*y)*(x+3*y), vs[:2]) == {}
    print("CICY 4756 rates", rates)
    tie_test()
    # Subdivide a tetraquadric face in a way introducing a new timelike vertex.
    value = 0
    for v in (x, y, z):
        F = s.expand(tetra.subs({t: t+v for t in (x, y, z) if t != v}))
        d, leading, _ = count(F, vs)
        assert d == 1
        value += leading
    assert s.simplify(value - 4*s.pi) == 0
    print("Subdivision total", s.simplify(value))



def tail(F, variables):
    """Rate for finite-volume sectors. Check every nonempty proper prefix set."""
    from itertools import combinations
    n = len(variables)
    assert fast_exponent(F, variables) == 0
    support = s.Poly(F, *variables).monoms()
    M = s.Poly(s.hessian(F, variables).det(method="berkowitz"), *variables)
    assert not M.is_zero
    rates = {}
    for k in range(1, n):
        for I in combinations(range(n), k):
            q = max(sum(a[i] for i in I) for a in support)
            h = max(sum(a[i] for i in I) for a in M.monoms())
            nu = n*q - 2*k - h
            assert nu > 0
            if q < 3:
                rates["".join(str(variables[i]) for i in I)] = nu
    return rates


def tie_test():
    v = s.Symbol("v")
    F = (w+v)*((x+y+2*z+2*w+2*v)*(y+2*z+2*w+2*v)-z*z-(w-v)**2)
    rates = tail(F, (*vs, v))
    assert min(rates.values()) == rates["x"] == rates["xyz"] == 2
    assert rates["xy"] > rates["xyz"]
    print("Tied rates", rates)


if __name__ == "__main__":
    tests()
