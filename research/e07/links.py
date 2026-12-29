"""Exact closed link words of rank two. Zero denotes an oscillator."""
from math import gcd, isqrt
from collections import defaultdict
from functools import cache


def rotate(seq, i):
    i %= len(seq)
    return seq[i:] + seq[:i]


def dihedral(w):
    return {rotate(v, j) for v in [w, w[::-1]] for j in range(len(w))}


def canon(w):
    return min(dihedral(w))


@cache
def root(n):
    """Return b,a with sqrt(n)=a sqrt(b), b squarefree."""
    assert n > 0
    a = 1
    for p in range(2, isqrt(n)+1):
        while n % (p*p) == 0:
            n //= p*p
            a *= p
    return n, a


@cache
def factor(d, x, y):
    """Unnormalised cos + i sin of an admissible edge."""
    m = d-2
    if x*y:
        return root(x*y), root(m*(m+x+y))
    return root(x+y), root(m)


def product(z, f):
    # z maps (imaginary bit, squarefree radicand) to integer coefficient
    result = defaultdict(int)
    for (i, a), c in z.items():
        for j, (b, s) in enumerate(f):
            g = gcd(a, b)
            result[i ^ j, (a//g)*(b//g)] += (-1 if i*j else 1)*c*s*g
    return {k:v for k,v in result.items() if v}


def positive_real(z):
    if any(i for i, a in z):
        return False
    # Nonzero product. Enclose the real part by dyadic integer bounds.
    assert z
    shift = 16
    while True:
        low = sum(isqrt(a << (2*shift))*v + min(v, 0) for (i,a),v in z.items())
        high = low + sum(abs(v) for v in z.values())
        if low > 0 or high < 0:
            return low > 0
        shift *= 2


def valid(d, x, y):
    return 0 < x+y <= (11-d if x*y else 10-d)


@cache
def polygons(d):
    """All representatives in 6..9. Every angle lies in [pi/4, pi/2)."""
    assert 6 <= d <= 9
    words = set()

    def extend(w, z):
        if len(w) >= 5 and valid(d, w[-1], w[0]):
            if positive_real(product(z, factor(d, w[-1], w[0]))):
                words.add(canon(w))
        if len(w) == 8:
            return
        for x in range(w[0], 11-d):
            if valid(d, w[-1], x):
                extend(w+(x,), product(z, factor(d, w[-1], x)))

    for x in range(11-d):
        extend((x,), {(0, 1):1})
    return frozenset(words)


def show(w):
    return ''.join(map(str,w))


if __name__ == '__main__':
    for dim in range(9, 5, -1):
        print(dim, *map(show, sorted(polygons(dim))))
