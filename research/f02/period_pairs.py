"""First charge and multiplicity spectra of distinct symmetric W=0 period pairs."""
from collections import Counter, defaultdict
from functools import cache
from math import gcd, isqrt, lcm
from torus_counts import forms


@cache
def split(D):
    """Write the negative discriminant as -delta * b^2, -delta fundamental."""
    for b in range(isqrt(D//3), 0, -1):
        if D % (b*b) == 0 and D//(b*b) % 4 in (0, 3):
            return D//(b*b), b
    raise ValueError("Invalid discriminant")


@cache
def primes(n):
    factors = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def symbol(delta, p):
    """Kronecker symbol (-delta / p)."""
    if delta % p == 0:
        return 0
    if p == 2:
        return 1 if -delta % 8 == 1 else -1
    return 1 if pow(-delta, (p-1)//2, p) == 1 else -1


def units(D):
    return {3: 3, 4: 2}.get(D, 1)


def fibers(delta, e, k):
    """Size of a class fiber from conductor e*k to conductor e."""
    count = k
    for p in primes(k):
        if e % p:
            count = count//p * (p-symbol(delta, p))
    D = delta*e*e
    count *= units(D*k*k)
    assert count % units(D) == 0
    return count//units(D)


def grouped(X):
    classes = defaultdict(list)
    for q, D, t in forms(X):
        classes[D].append(q)
    return dict(classes)


def terms(X, D, classes):
    """For one source, yield target discriminant magnitude, scale, form, frequency."""
    t = D//gcd(D, 3)
    delta, b = split(D)
    f = b//gcd(b, 3)
    for e in range(1, f+1):
        if f % e:
            continue
        m = f//e
        for k in range(1, X//(m*t)+1):
            if gcd(k, m) != 1:
                continue
            scale = t*m*k
            size = fibers(delta, e, k)
            for form in classes[delta*e*e]:
                if scale*form[0] <= X:
                    yield delta*(e*k)**2, scale, form, size


def first_charges(X):
    """The value at n counts pairs whose least normalized charge is n."""
    classes = grouped(X)
    first = Counter()
    for D, source in classes.items():
        for _, scale, (a, _, _), size in terms(X, D, classes):
            first[scale*a] += len(source)*size
    return first


def represented(q, limit):
    """Half the nonzero representation numbers, as a multiset of values."""
    a, b, c = q
    D = 4*a*c-b*b
    for y in range(isqrt(4*a*limit//D)+1):
        k = isqrt(4*a*limit-D*y*y)
        lo = -((k+b*y)//(2*a))
        if not y:
            lo = 1
        for x in range(lo, (k-b*y)//(2*a)+1):
            value = a*x*x+b*x*y+c*y*y
            assert 0 < value <= limit
            yield value


def spectrum(X, D, classes):
    """For a fixed source, return the multiplicity of each target spectrum."""
    result = Counter()
    for target, scale, q, freq in terms(X, D, classes):
        rows = Counter(represented(q, X//scale))
        assert min(rows) == q[0]
        w = units(target)
        assert all(k % w == 0 for k in rows.values())
        hits = tuple(sorted((scale*j, k//w) for j, k in rows.items()))
        result[target, hits] += freq
    return result


def full_spectrum(D, target, hits):
    """Remove the remaining spatial stabilizer from a row-lattice spectrum."""
    w = units(target)
    divisor = lcm(units(D), w)//w
    assert all(k % divisor == 0 for _, k in hits)
    return tuple((n, k//divisor) for n, k in hits)


def summarize(X):
    first, at_charge, rows, full = Counter(), Counter(), Counter(), Counter()
    classes = grouped(X)
    mult = Counter()
    for D, source in classes.items():
        for (target, hits), freq in spectrum(X, D, classes).items():
            count = freq*len(source)
            first[hits[0][0]] += count
            for n, h in hits:
                rows[n] += count*h
                at_charge[n] += count
            fluxes = full_spectrum(D, target, hits)
            mult[sum(h for _, h in fluxes)] += count
            for n, h in fluxes:
                full[n] += count*h
    assert first == first_charges(X)
    assert sum(mult.values()) == sum(first.values())
    assert sum(h*k for h, k in mult.items()) == sum(full.values())
    return first, at_charge, rows, full, mult


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    first, at_charge, rows, full, mult = summarize(1000)
    print("X  row lattices  flux orbits  distinct pairs  sum over exact charges")
    for X in (10, 100, 250, 500, 666, 1000):
        print(X, *(sum(c[n] for n in range(1, X+1)) for c in (rows, full, first, at_charge)))
    print("First appearances 1 to 10", [first[n] for n in range(1, 11)])
    print("Pairs at each charge 1 to 10", [at_charge[n] for n in range(1, 11)])
    print("Multiplicity 1 to 10", [mult[n] for n in range(1, 11)])
    print("Maximum", max(mult), "sum of squares", sum(h*h*k for h, k in mult.items()))
    print("First appearances through 30000", sum(first_charges(30000).values()))
