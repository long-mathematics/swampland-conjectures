"""An isolated square-eight non-Hodge example with a cubic squared height.

All operations in Q[a]/(a^3-a^2-a+1/2) are exact.
"""
from fractions import Fraction as F
from itertools import permutations

from minimum import B, tensor


class Cubic(tuple):
    def __new__(cls, u=0, v=0, w=0):
        return tuple.__new__(cls, map(F, (u, v, w)))

    def __neg__(self):
        return Cubic(*(-x for x in self))

    def __add__(self, y):
        if not isinstance(y, Cubic):
            y = Cubic(y)
        return Cubic(*(a+b for a, b in zip(self, y)))

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        if not isinstance(y, Cubic):
            y = Cubic(y)
        c = [F(0)]*5
        for i, u in enumerate(self):
            for j, v in enumerate(y):
                c[i+j] += u*v
        for k in (4, 3):
            c[k-1] += c[k]
            c[k-2] += c[k]
            c[k-3] -= c[k]/2
        return Cubic(*c[:3])

    __rmul__ = __mul__


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def det(m):
    total = 0
    for p in permutations(range(4)):
        x = 1
        for i in range(4):
            x *= m[i][p[i]]*(-1)**sum(j > p[i] for j in p[:i])
        total += x
    return total


def numerator(x, y2):
    return [[-x, x*x+y2], [-1, x]]


def check():
    a = Cubic(0, 1)
    u = 1+2*a-3*a*a
    h = 1-2*a*a
    assert 4*u*u*u+16*u*u == Cubic(37)
    assert h*h*u == 4-4*a-11*a*a
    r = tensor([B, B])
    m = [[0, -1, -1, 1], [1, 0, 0, 1], [-1, 0, 0, -1], [1, 0, 1, 0]]
    d = mul(mul(mul(r, list(zip(*m))), r), m)
    # Five evaluations certify an equality of degree-four polynomials.
    for t in range(5):
        assert det([[t*(i == j)-x for j, x in enumerate(row)] for i, row in enumerate(d)]) == \
            t*(t**3-8*t*t+16*t-4)
    left = tensor([numerator(a, u), numerator(-a, u)])
    right = tensor([numerator(-a, u), numerator(2*a*a+a, h*h*u)])
    assert [[h*x for x in row] for row in mul(left, m)] == mul(m, right)
    print('Q=8, simple spectrum, intertwining and height polynomial verified')


if __name__ == '__main__':
    check()
