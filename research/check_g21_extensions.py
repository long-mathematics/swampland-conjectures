"""Finite parts of the G21 extension. Python 3.9+ and SymPy.
These checks do not test the existence of a geometric model for trace data.
"""
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, lcm, prod
from fractions import Fraction as Q
from sympy import symbols, expand, gcd as poly_gcd, resultant


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def partitions(total, size, lower=1):
    return {a[::-1] for a in combinations_with_replacement(
        range(lower, total+1), size) if sum(a) == total}


def schoen():
    four = {a for a in partitions(12, 4) if square(prod(a))}
    assert four == {(9,1,1,1),(8,2,1,1),(6,3,2,1),(5,5,1,1),(4,4,2,2),(3,3,3,3)}
    five = {a for a in partitions(12, 5) if a[-2] >= 2}
    assert five == {(5,2,2,2,1),(4,3,2,2,1),(3,3,3,2,1),(4,2,2,2,2),(3,3,2,2,2)}
    # Rank-one necessary bound and height test for prime torsion.
    def passes(a, add=1):
        r = prod(a)*add // lcm(add, *a)
        for p in (2, 3, 5, 7):
            if r % p:
                continue
            if add > 1 and add % p:
                return False
            corrections = [[Q(j*(m-j),m) for j in range(m) if p*j % m == 0]
                           for m in (*a,add)]
            if not any(sum(t) == 2 for t in product(*corrections)):
                return False
        return True
    assert {a for a in five if passes(a)} == {(4,3,2,2,1),(3,3,3,2,1),(4,2,2,2,2)}
    mixed = {(m,a) for m in (2,3) for a in partitions(11-m,3,2) if passes(a,m)}
    assert mixed == {(2,(4,3,2)),(3,(3,3,2))}
    print('Schoen filters', sorted(four), sorted(mixed))

    t, r, x = symbols('t r x')
    # The Tate order-five equation; eliminate y to an ordinary cubic.
    cubic = 4*(x**3-t*x**2)+((1-t)*x-t)**2
    assert expand(-resultant(cubic, cubic.diff(x), x)/64-t**5*(t**2-11*t-1)) == 0
    assert poly_gcd(t**5*(t**2-11*t-1), (t**2-6*t+1)**2+24*t*(1-t)) == 1
    # III432 and IV332 supports.
    a = 2*t**2-(1+r)*t-(1-r)**2/4
    b = t*t*(t-1)*(t-r)
    assert expand(4*a.subs(t,r)-(r-1)*(3*r+1)) == 0
    assert expand((a*a-4*b).subs(r,-Q(1,3))-16*(3*t+1)/81) == 0
    h = -Q(1,3)
    cross = {h,1/h,1-h,1/(1-h),h/(h-1),(h-1)/h}
    assert len(cross) == 6 and cross.isdisjoint({-1,2,Q(1,2)})
    b = -4*t*(t-1)
    assert expand(3**3-27*b-27*(2*t-1)**2) == 0
    assert sum(x*y for x,y in zip((3,3,2,3),(2,2,4,4))) == 32
    print('Tate discriminant, additive support and mixed example passed')


def test_intersections():
    count = 0
    for n in range(1, 21):
        for a, d in product(range(1, n+1), repeat=2):
            if n % a or n % d:
                continue
            for h in range(a):
                if (n//d)*h % a:
                    continue
                # n Z^2 inside <(a,0),(h,d)> inside Z^2.
                M = {(x,y) for x,y in product(range(n),repeat=2)
                     if not y % d and not (x-h*(y//d)) % a}
                assert len(M)*a*d == n*n
                for t in (0,1):
                    conj = {((x+t*y) % n, (-y) % n) for x,y in M}
                    b = a // gcd(a, 2*h+t*d)
                    assert len(M) == b*len(M & conj)
                    assert gcd(len(M), a*d) % b == 0
                    if a == n and d == 1 and not h and t == 1:
                        assert b == n
                    count += 1
    print('Intermediate lattices with reflection tested', count)


def divisors(n):
    return {x for d in range(1, isqrt(n)+1) if n % d == 0 for x in (d, n//d)}


def away(n, p):
    while n % p == 0:
        n //= p
    return n


def candidates(data):
    # Each pair consists of a rational prime and trace at a degree-one place.
    assert len({p for p,a in data}) >= 2
    delta = [(p, 4*p**3-a*a) for p,a in data]
    assert all(d > 0 for p,d in delta)
    return {-D for D in divisors(prod(d for p,d in delta))
            if (-D)%4 in (0,1) and all(square(d*D) and d % away(D,p) == 0
                                      for p,d in delta)}


def traces():
    # Cubes of the Gaussian numbers 2+i and 3+2i.
    assert candidates([(5,4), (13,-18)]) == {-4}
    # Two different quadratic fields rule out the absolute CM hypothesis.
    assert candidates([(2,1),(3,7)]) == set()
    # Inert sign test, clearing each residual characteristic separately.
    good = set()
    for b,c in product((1,31), (49,59)):
        for n in divisors(b*c):
            if square(b*n) and square(c*n) and b % away(n,2) == 0 and c % away(n,3) == 0:
                good.add((b,c,n))
    assert good == {(1,49,1)}
    # The CM counterexample to the multiple-cover rule without alignment.
    assert 1 - 4*2*3 == -23
    x, norm = Q(1,4), Q(3,2)
    assert 0 < x < Q(1,2) and norm > 1 and 2*x == Q(1,2) and -3*x/norm == -Q(1,2)
    print('Synthetic CM-order test and inert index test passed')


if __name__ == '__main__':
    schoen()
    test_intersections()
    traces()
