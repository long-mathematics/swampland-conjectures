"""Exact counts for torus.md in the standard library. X bounds Q^0 / 192."""

from collections import Counter
from functools import lru_cache
from itertools import accumulate
from math import gcd, isqrt


def forms(X):
    """Primitive integral representatives for the half-open modular domain."""
    for a in range(1, isqrt(X)+1):
        for b in range(-a+1, a+1):
            for c in range(a, (3*X+b*b)//(4*a)+1):
                if (a == c and b < 0) or gcd(a, b, c) != 1:
                    continue
                D = 4*a*c-b*b
                t = D//gcd(D, 3)
                if t <= X:
                    yield (a, b, c), D, t


def divisors(Y):
    sigma = [0]*(Y+1)
    for i in range(1, Y+1):
        for j in range(i, Y+1, i):
            sigma[j] += i
    return list(accumulate(sigma))


@lru_cache(maxsize=None)
def ideals(w, Y):
    """Index at most Y, including the unit ideal. w=2 Gaussian, w=3 Eisenstein."""
    assert w in (2, 3)
    m = isqrt(2*Y)
    count = sum(1 for i in range(-m, m+1) for j in range(-m, m+1)
                if 0 < i*i+j*j-(w == 3)*i*j <= Y)
    assert count % (2*w) == 0
    return count//(2*w)


def counts(X):
    prefix = divisors(X)
    raw = {}
    quotient = {}
    for q, D, t in forms(X):
        Y = X//t
        raw[q] = prefix[Y]
        w = {3: 3, 4: 2}.get(D, 1)
        n = raw[q] + (w-1)*ideals(w, Y) if w > 1 else raw[q]
        assert n % w == 0
        quotient[q] = n//w
    return raw, quotient


def cut(X, limit):
    """Joint cut using the primitive shortest vector, for integer limit >= 2."""
    assert isinstance(limit, int) and limit >= 2
    total = 0
    for (a, b, c), D, t in forms(X):
        if D < 4*a*a*limit*limit:
            continue
        I = 3 if D % 3 == 0 else 9
        Y = X//t
        bound = isqrt(D*(2*a*I*Y)**2)//limit
        for j in range(isqrt(bound//D)+1):
            m = isqrt(bound-D*j*j)
            for s in range((b*j-m+2*a-1)//(2*a), (b*j+m)//(2*a)+1):
                if not j and s <= 0:
                    continue
                e, f = b*j+a*s, c*j+b*s
                if e%3 or f%3:
                    continue
                k = gcd(j, s)
                if (e//k)%3 or (f//k)%3:
                    k //= 3
                R = a*s*s-b*j*s+c*j*j
                lower = isqrt(((2*limit*R)**2-1)//(D*(I*k)**2))+1
                total += k*max(0,Y//k-lower+1)
    return total


def cut_by_reduction(X, limit):
    """Cross-check by listing each row lattice and reducing its binary form."""
    result = 0
    for (a, b, c), D, t in forms(X):
        if D < 4*a*a*limit*limit:
            continue
        if D % 3:
            M, N = (3, 0), (0, 3)
        elif a % 3:
            M, N = (1, (-b*a) % 3), (0, 3)
        else:
            M, N = (3, 0), (0, 1)
        index = M[0]*N[1]-M[1]*N[0]

        def norm(r, s):
            j, k = r*M[0]+s*N[0], r*M[1]+s*N[1]
            return a*k*k-b*j*k+c*j*j

        for u in range(1, X//t+1):
            for w in range(1, X//(u*t)+1):
                for v in range(u):
                    A, C = norm(u, 0), norm(v, w)
                    B = norm(u+v, w)-A-C
                    while True:
                        if A > C:
                            A, C = C, A
                        if abs(B) <= A:
                            break
                        h = (B+A)//(2*A)
                        B, C = B-2*h*A, C-h*B+h*h*A
                    assert 4*A*C-B*B == D*(index*u*w)**2
                    if D*(index*u*w)**2 >= 4*A*A*limit*limit:
                        result += 1
    return result


def cutoff_table():
    for X in (10, 100, 250, 500, 1000):
        raw, quotient = counts(X)
        N = sum(quotient.values())
        print(X, sum(raw.values()), N)
        if X in (10, 1000):
            print("top multiplicities", sorted(quotient.values(), reverse=True)[:10])
            print("fractions in percent, shown to 3 significant digits",
                  [f"{100*k/N:.3g}" for k in sorted(quotient.values(), reverse=True)[:10]])
    f = [sum(counts(x)[1].values()) for x in range(11)]
    assert [b-a for a, b in zip(f, f[1:])] == [1, 1, 2, 5, 4, 4, 5, 13, 6, 12]
    print("small densities", Counter(counts(10)[1].values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to retain sanity checks.")
    cutoff_table()
    for level in (2, 5, 10):
        result = cut(1000, level)
        assert result == cut_by_reduction(1000, level)
        assert cut(4*level*level-1, level) == 0 < cut(4*level*level, level)
        print("joint cut", level, result)
