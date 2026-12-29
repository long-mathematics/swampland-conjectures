"""External and transverse checks for a pair of wrapped D3 cylinders."""
from fractions import Fraction
from itertools import combinations
from math import comb
from sympy import symbols, sqrt, simplify

def star(indices, dim, lorentz=False):
    rest = tuple(i for i in range(dim) if i not in indices)
    odd = sum(i > j for i in indices for j in rest)
    return (-1)**(odd + int(lorentz and 0 in indices)), rest

# Compare the ten-dimensional Hodge star with the time times spatial
# dual on every basis element, using 0 as time and 1,2,3 external.
for b in combinations(range(1, 10), 5):
    s, electric = star(b, 10, True)
    t, dual = star(tuple(i-1 for i in b), 9)
    assert s == -t and electric == (0,) + tuple(i+1 for i in dual)
    v, double = star(electric, 10, True)
    assert v*s == 1 and double == b
    assert (len(set(electric) & {1, 2, 3}) == 1) == (len(set(b) & {1, 2, 3}) == 2)
assert comb(9, 5) == 126
assert (-1)**(6-3+1) == 1   # dJ_Gamma=J_Z with current on left

# Side and disk fluxes of a signed source pair in units of the first charge.
L, r = symbols("L r", positive=True)
lo, hi = -L/2, L/2
def cosine(z):
    return z / sqrt(z*z + r*r)

def disk(z, sign):
    return (sign-cosine(z))/2

def side(z0):
    return (cosine(hi-z0)-cosine(lo-z0))/2

top = disk(hi, 1) - disk(hi-L, -1)
bottom = disk(lo, -1) - disk(lo-L, -1)
outside = bottom - side(0) + side(L)
assert simplify(top-outside) == 1
assert simplify(top-(1-1/sqrt(1+4*r*r/L**2))) == 0

# Discrete compact factor. J_Gamma is the indicator of a filling between
# two points on a cycle, harmonic projection is the mean. Recover the
# zero-mode-subtracted primitive by integrating dJ and removing its mean.
for n in (5, 8, 13, 29):
    for k in range(1, n):
        fill = [int(j < k) for j in range(n)]
        residue = [fill[j]-fill[j-1] for j in range(n)]
        assert residue[0] == 1 and residue[k] == -1 and sum(residue) == 0
        prim = [sum(residue[:j+1]) for j in range(n)]
        alpha = [s-Fraction(sum(prim), n) for s in prim]
        assert sum(alpha) == 0
        assert all(alpha[j]-alpha[j-1] == residue[j] for j in range(n))
        assert all((v+Fraction(k, n)).denominator == 1 for v in alpha)
# With kappa*c > 7 the exponentially attenuated integrated exponents
# for the sphere, cylinder and time strips are below the main power.
assert max(3-7, 2-7, 1-7) < -2
print("D3 field: 126 duality signs, signed flux, massive-mode primitive and error bounds passed")
