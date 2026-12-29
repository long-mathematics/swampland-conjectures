"""Finite checks for triples.md. Run with Python 3.10+ from this directory."""
from math import comb
from fractions import Fraction
from trace import frobenius, factors, squarefree


def add(*series):
    return [sum(a[k] for a in series if k < len(a))
            for k in range(max(map(len, series)))]


def scale(b, s):
    return [b*x for x in s]


def mul(a, b, size=None):
    c = [0]*min(len(a)+len(b)-1, size or len(a)+len(b)-1)
    for i, x in enumerate(a[:len(c)]):
        for j, y in enumerate(b[:len(c)-i]):
            c[i+j] += x*y
    return c


def power(a, k, size=None):
    c = [1]
    for _ in range(k):
        c = mul(c, a, size)
    return c


def modular(size):
    # q*j(q) from E_4^3 and Delta/q.
    E = [1]+[240*sum(d**3 for d in range(1, i+1) if i % d == 0)
             for i in range(1, size)]
    delta = [1]
    for d in range(1, size):
        part = [0]*size
        for j in range(min(24, (size-1)//d)+1):
            part[j*d] = (-1)**j*comb(24, j)
        delta = mul(delta, part, size)
    cube = power(E, 3, size)
    J = []
    for k in range(size):
        J.append(cube[k]-sum(J[i]*delta[k-i] for i in range(k)))
    assert J[:3] == [1, 744, 196884]
    # J*u = q*(1+27*u)*(1+243*u)^3.
    u = [0]
    for k in range(1, size):
        rhs = mul(add([1], scale(27, u)),
                  power(add([1], scale(243, u)), 3, k), k)
        u.append(rhs[k-1]-sum(u[i]*J[k-i] for i in range(k)))
    assert u[:4] == [0, 1, 12, 90]
    return u


def certificate():
    n = 73
    u = modular(n)
    v = [u[i//5] if i % 5 == 0 else 0 for i in range(n)]
    h = mul(u, v, n)
    f = mul(add([27], scale(729, u)), add([27], scale(729, v)), n)
    # Triangular recursion for F(g) = f mod q^73.
    def F(g):
        return power(add([9], scale(81, add(g, mul(g, g, n)))), 3, n)
    g = [0]
    for i in range(1, n):
        known = F(g+[0])[i]
        t, rem = divmod(f[i]-known, 3*81*81)
        assert not rem
        g.append(t)
    assert g[:4] == [0, 1, 2, 5]
    assert F(g) == f
    assert power(g, 6, n) == h
    print("Degree five: both identities through q^72")


def coprime(a, b, p):
    # A coprime reduction with leading terms intact suffices.
    def trim(a):
        while a and not a[-1] % p:
            a.pop()
        return a
    assert a[-1] % p and b[-1] % p
    while b:
        while len(a) >= len(b):
            x = a[-1]*pow(b[-1], -1, p) % p
            for i in range(1, len(b)+1):
                a[-i] = (a[-i]-x*b[-i]) % p
            trim(a)
        a, b = b, a
    assert len(a) == 1


def branch():
    F = power([9, 81, 81], 3)
    S = [27*x for x in (2, 27, 270, 1215, 2430, 2187)]
    assert add(F, [729], scale(-27, S)) == [0]*6+[729**2]
    H = [1, 10, 47, 90, 81]
    assert add(power(S, 2), scale(-4, F)) == scale(
        531441, [0, 0]+mul(power([1, 5, 9], 2), H))
    r = add(*(scale(x, power([-1, -1], i)) for i, x in enumerate(H)))
    d = [i*H[i] for i in range(1, len(H))]
    coprime(H[:], d, 7)
    coprime(H[:], r, 7)
    print("Branch quartic square-free, coprime to reflection")


def exception():
    a = (-45)**3
    for p, tr, sign, sf in [(11, (-191, 26449, -5914511), -1, 606),
                            (13, (79, 56369, -6274241), 1, 166)]:
        counts, eps, D = frobenius(p, Fraction(6**6, a))
        assert counts == tr and eps == sign
        x, y = factors(p, a)
        assert D*p**8 == x*y and squarefree(x*y) == sf
    assert (303*pow(83, -1, 8)) % 8 == 5
    print("Exceptional fibre: distinct square classes already over Q_2")


if __name__ == "__main__":
    certificate()
    branch()
    exception()
