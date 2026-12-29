"""Distinct axiodilaton values. Test each first charge, then Table 5."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import gcd, lcm
from period_direct import triangular
from period_pairs import fibers, grouped, primes, split, symbol, units


def fields(X):
    out = {}
    for d, sources in grouped(X).items():
        if split(d)[1] == 1:
            t = d//gcd(d, 3)
            out[d] = len(sources)*sum(fibers(d, 1, g) for g in range(1, X//t+1))
    return out


def allowed(d, g, k):
    """Support at normalized charge k times the first charge."""
    return all(p == 3 or g % p == 0 or symbol(d, p) != -1 or k % (p*p) == 0
               for p in primes(k))


def valuation(k, p):
    a = 0
    while k % p == 0:
        k //= p
        a += 1
    return a


@cache
def ideals(d, e, n):
    """All invertible integral ideals in order e with index n."""
    ways = 1
    for p in primes(n):
        chi = symbol(d, p)
        a = valuation(e, p)
        v = valuation(n, p)
        while a and v:
            if v == 1:
                return 0
            ways *= p-chi if a == 1 else p
            a -= 1
            v -= 2
        ways *= sum(chi**i for i in range(v+1))
    return ways


@cache
def charges(X, d, g):
    first = d//gcd(3, d)*g
    result = Counter()
    for b in range(1, X//first+1):
        D = d*b*b
        t = D//gcd(3, D)
        f = b//gcd(3, b)
        e = gcd(f, g)
        scale = t*(f//e)*(g//e)
        if scale > X:
            continue
        u = units(d*e*e)
        div = lcm(units(D), units(d*g*g))
        assert u % div == 0
        factor = (u//div)*fibers(d, e, b//e)
        for r in range(1, X//scale+1):
            count = ideals(d, e, r)
            if count:
                result[scale*r] += factor*count
    assert result[first] == 1
    assert set(result) == {k*first for k in range(1, X//first+1) if allowed(d, g, k)}
    return result


def direct(X):
    """Compare every target spectrum after varying U, using triangular bases."""
    spectra = defaultdict(dict)
    for D, qs in grouped(X).items():
        for q in qs:
            for n, target in triangular(q, X):
                hits = spectra[target]
                # In units of one sixth of an orbit, accounting for the stabilizer.
                weight = 6
                if D == 3 and target != (1, 1, 1):
                    weight = 2
                if D == 4 and target != (1, 0, 1):
                    weight = 3
                hits[n] = hits.get(n, 0)+weight
    out = Counter()
    total = 0
    for (a, b, c), hits in spectra.items():
        d, g = split(4*a*c-b*b)
        expected = charges(X, d, g)
        assert set(hits) == set(expected)
        assert all(hits[n] == 6*v for n, v in expected.items())
        out[d] += 1
        total += sum(expected.values())
    assert out == fields(X)
    print("Checked", total, "orbits and", charges.cache_info().currsize, "orders")
    return out


def local_means():
    """Exhaust the small local triples in the secondary term for T."""
    for p in (2, 3, 5, 7):
        q = 16 if p == 2 else p*p
        unramified = ramified = trace = 0
        for a, h, c in product(range(q), repeat=3):
            d = 4*a*c-h*h
            if d % p:
                unramified += 1
                trace += symbol(d, p)
            elif (d % 16 in (4, 8) if p == 2 else d % q != 0):
                ramified += 1
        assert unramified*p == q**3*(p-1)
        assert trace*p**2 == q**3*(p-1)
        assert ramified*p**4 == q**3*(p*p-1)*(p-1)


def check_table():
    # Orientifold N_flux column, tenths of one percent. See axiodilaton.md.
    data = [(1, 48), (2, 21), (3, 598), (5, 6), (6, 42), (7, 25), (11, 13),
            (15, 87), (21, 7), (23, 5), (30, 3), (39, 25), (51, 12), (87, 7)]
    counts = fields(666)
    total = sum(counts.values())
    assert total == 158608
    for m, expected in data:
        v = counts[m if m % 4 == 3 else 4*m]
        assert abs(1000*v-expected*total)*2 < total
        print(m, v, f"{expected//10}.{expected%10}%")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for X in (10, 100, 250, 500, 666, 1000):
        by_field = fields(X)
        print(X, len(by_field), "fields,", sum(by_field.values()), "values")
    local_means()
    check_table()
    assert sum(direct(1000).values()) == 358387
    print("Direct charge spectra and field totals passed at X=1000")
