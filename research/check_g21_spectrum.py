"""Finite checks for Sections 3, 5 and 6 of the G21 spectrum draft.

Use Python 3.10+ without optimization. All operations are exact.
"""
from itertools import permutations, product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("This program uses assertions. Run without -O.")


def reduced(D):
    """One positive primitive form per proper class, with positive edge sign."""
    for a in range(1, isqrt(-D // 3) + 1):
        for b in range(-a, a + 1):
            c, r = divmod(b*b - D, 4*a)
            if r or c < a or gcd(a, b, c) != 1:
                continue
            if b < 0 and (abs(b) == a or a == c):
                continue
            yield a, b, c


retained = (-3, -4, -7, -12, -16, -27, -108, -243)
excluded = (-48, -64, -36)
for D in retained + excluded:
    forms = list(reduced(D))
    real = [(a,b,c) for a,b,c in forms if b == 0 or b == a or a == c]
    assert len(real) == (1 if D in retained else 2)
    if D in retained:
        assert real[0][0] == 1
    print(D, "reduced", forms, "real", real)
assert list(reduced(-108)) == [(1,0,27), (4,-2,7), (4,2,7)]
assert len(list(reduced(-243))) == 3


def candidates(n):
    """Column Hermite forms of n*M in O for index [M:O]=n.

    Conjugation, 6*zeta and the cyclic period are the only extra tests.
    """
    for a in range(1, n+1):
        d, r = divmod(n, a)
        if r:
            continue
        for b in range(a):
            def contains(x, y):
                return y % d == 0 and (x - b*(y//d)) % a == 0
            assert contains(n, 0) and contains(0, n)
            cols = ((a, 0), (b, d))
            if not all(contains(x-y, -y) and contains(-6*y, 6*(x-y))
                       for x, y in cols):
                continue
            if n % 3 == 0 and not contains(n//3, 0):
                continue
            f = next(k for k in range(1, 7)
                     if all(contains(-k*y, k*(x-y)) for x, y in cols))
            yield a, b, d, f


for n, expected in [(24, (2,0,12,6)), (8, (2,0,4,2)), (3, (1,0,3,3))]:
    found = list(candidates(n))
    assert found == [expected], found
    print("index", n, "HNF (a,b,d), conductor", found[0])


# Use the numbers 0,1,2,3 as bit vectors with addition by xor.
plane = tuple(range(4))
GL = {(0,)+p for p in permutations(plane[1:])}
involutions = [J for J in GL if J != plane and all(J[J[i]] == i for i in plane)]
assert len(involutions) == 3
for T in GL - set(involutions) - {plane}:
    assert all(T[i] != i for i in plane[1:])
    assert (T[1] & 1) ^ (T[2] >> 1) == 1  # binary trace
tests = 0
for A, B in product(GL, repeat=2):
    C = tuple(a ^ b for a, b in zip(A, B))
    if C not in GL:
        continue
    M = ((0,)*4, A, B, C)
    for x in GL:
        phi = tuple(M[h][x[h]] for h in plane)
        if phi not in GL:
            continue
        for J in involutions:
            shifts = [s for s in plane if all(M[h][s] == J[phi[h]] for h in plane)]
            assert len(shifts) == 1
            tests += 1
assert tests == 108
print(tests, "binary plane configurations with unique shift")


# Verify the cubic and the explicit singular modulus in Z[a]/(a^3-2).
# Use integer triples rather than numerical approximations to j.
def add(*terms):
    return tuple(map(sum, zip(*terms)))


def scale(n, x):
    return tuple(n*v for v in x)


def mul(x, y):
    a, b, c = x
    d, e, f = y
    return (a*d+2*b*f+2*c*e, a*e+b*d+2*c*f, a*f+b*e+c*d)


one = (1, 0, 0)
zero = (0, 0, 0)
x = (-1, -2, -2)
x2 = mul(x, x)
x3 = mul(x2, x)
assert add(x3, scale(3, x2), scale(-21, x), scale(25, one)) == zero
# Velu quotient by (-1,0), then quotient by the two points over x.
A = scale(-5*3, one)
B = scale(1-7*(-3), one)
t = add(scale(3, x2), A)
w = add(scale(2, add(x3, mul(A, x), B)), mul(t, x))
U, V = add(A, scale(-10, t)), add(B, scale(-14, w))
four_u3 = scale(4, mul(U, mul(U, U)))
denominator = add(four_u3, scale(27, mul(V, V)))
j = (50337742902000, 39953093016000, 31710790944000)
assert denominator != zero
assert mul(j, denominator) == scale(1728, four_u3)
print("D=-108: j in the basis 1, cbrt(2), cbrt(4)", j)
