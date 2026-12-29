"""Pure Python counts in the quotient of the sextic Dwork family.

Use Y_u : u*y0^6 + sum_{i>0} yi^6 = 6*prod yi.
No external tables or finite-field libraries. Python 3.10+.
"""
from fractions import Fraction as Q
from functools import cache
from math import prod, gcd, isqrt


def digits(k, p, n):
    return [(k // p**i) % p for i in range(n)]


def pack(a, p):
    return sum((x % p)*p**i for i, x in enumerate(a))


def generator(p, n):
    # Find a primitive polynomial. In the proposed quotient multiply
    # the state by X. Visiting all nonzero elements proves the field
    # property and that X gives a generator.
    q = p**n
    for v in range(1, q):
        if v % p == 0:
            continue
        coeff = digits(v, p, n)
        x, seq = 1, []
        while True:
            seq.append(x)
            a = digits(x, p, n)
            x = pack([b+c*a[-1] for b, c in zip([0]+a[:-1], coeff)], p)
            if x == 1:
                break
            assert 0 < x < q and len(seq) < q
        if len(seq) == q-1:
            assert len(set(seq)) == q-1
            return seq
    raise AssertionError("No primitive polynomial")


def conv(a, b):
    """Exact cyclic convolution, using disjoint base-256 blocks."""
    n = len(a)
    assert len(b) == n and min(a) >= 0 and min(b) >= 0
    # Every coefficient, before or after wrapping, is <= sum(a)*sum(b).
    w = 1+(sum(a)*sum(b)).bit_length()//8

    def number(x):
        return int.from_bytes(b''.join(c.to_bytes(w, 'little') for c in x), 'little')

    c = (number(a)*number(b)).to_bytes(2*n*w, 'little')
    z = [int.from_bytes(c[j:j+w], 'little') for j in range(0, len(c), w)]
    ans = [i+j for i, j in zip(z, z[n:])]
    assert sum(ans) == sum(a)*sum(b)
    if n <= 128:
        assert ans == [sum(a[i]*b[j-i] for i in range(n)) for j in range(n)]
    return ans


@cache
def counts(p, n):
    """Return primitive traces indexed by nonzero u in F_p."""
    assert p >= 5 and all(p % d for d in range(2, p))
    q = p**n
    M = q-1
    powers = generator(p, n)
    log = {x:i for i, x in enumerate(powers)}
    neg = log[p-1]
    assert 2*neg == M
    comp = {}
    for i, x in enumerate(powers):
        if i:
            a = [-y for y in digits(x, p, n)]
            a[0] += 1
            comp[i] = log[pack(a, p)]
    assert all(comp[j] == i for i, j in comp.items())

    def hist(values):
        r = [0]*M
        for j in values:
            r[j % M] += 1
        return r

    # Pairs summing to one or zero, distributed by log product.
    a = hist(i+j for i, j in comp.items())
    b = hist(neg+2*i for i in range(M))
    # Triples summing to one. The exceptional first coordinate 1
    # leaves a pair summing to zero. For triples summing to zero
    # the first coordinate is arbitrary nonzero, of log i.
    h = [x+y for x, y in zip(conv(hist(i+2*j for i,j in comp.items()), a), b)]
    h0 = conv(hist(3*i for i in range(M)), a)
    assert sum(h) == (M**3+1)//q and sum(h0) == (M**3-M)//q
    # Sextuples summing to one, split by the sums s and 1-s of
    # the triples. Include both s=0 and s=1.
    ordinary = conv(hist(3*(i+j) for i,j in comp.items()), conv(h, h))
    edge = conv(h, h0)
    six = [x+2*y for x,y in zip(ordinary, edge)]
    assert sum(six) == (M**6-1)//q
    return {u:six[(log[u]-6*log[6 % p]) % M] - (M**5+1)//q
            for u in range(1, p)}


def reduce_mod(u, p):
    return u.numerator*pow(u.denominator, -1, p) % p


def frobenius(p, u):
    """Traces, determinant sign and complementary determinant or None."""
    a = reduce_mod(u, p)
    assert a not in (0, 1)
    tr = tuple(counts(p, k)[a] for k in (1,2,3))
    x, y, z = (Q(t, p**(2*k)) for k,t in enumerate(tr,1))
    c2 = (x*x-y)/2
    c3 = (x**3-3*x*y+2*z)/6
    if not c2:
        assert c3 == 0
        return tr, None, None
    eps = c3/c2
    assert eps in (-1,1)
    s = x-eps
    b = c2-eps*s
    # Complementary D(T) = T^4-s T^3+b T^2-s T+1.
    D1, Dm1 = 2+b-2*s, 2+b+2*s
    return tr, int(eps), D1*Dm1


rows = {11: -Q(3,4)**6, 12: Q(3,5)**6, 13: -Q(1,80)**3}


def factors(p, a):
    """a = m^6. Good prime, p not dividing a. Use determinant cover."""
    a %= p
    if not a or (a-6**6) % p == 0:
        return None
    u = 6**6*pow(a, -1, p) % p
    e = 1 if pow(1-u, (p-1)//2, p) == 1 else -1
    x = counts(p, 1)[u]
    y = counts(p, 2)[u]
    # p^4 times b+2 and p^4 times 2s
    q = p*p
    assert (x*x-y) % 2 == 0
    b = (x*x-y)//2-e*q*x+3*q*q
    h = 2*q*(x-e*q)
    assert b >= abs(h)
    return b+h, b-h


def fast(p, a):
    r = factors(p, a)
    return prod(r) if r else None


def squarefree(n):
    assert n > 0
    a = 1
    p = 2
    while p*p <= n:
        k = 0
        while not n % p:
            k ^= 1
            n //= p
        if k:
            a *= p
        p = 3 if p == 2 else p+2
    return a*n


def prime_list(limit):
    return [p for p in range(5, limit+1)
            if all(p%i for i in range(2, isqrt(p)+1))]


@cache
def sieve_row(p):
    res = []
    for a in range(p):
        pair = factors(p, a)
        if pair and min(pair) > 0:
            x, y = map(squarefree, pair)
            res.append(x*y//gcd(x,y)**2)
        else:
            res.append(0)
    return res
