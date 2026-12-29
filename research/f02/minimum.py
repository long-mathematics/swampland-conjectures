"""Checks for minimum.md by direct enumeration using integer arithmetic."""
from itertools import product, combinations_with_replacement
from math import comb, isqrt, prod


def components():
    for sizes in [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]:
        k = len(sizes)
        balanced = 0
        for letters in product([-1, 1], repeat=sum(sizes)):
            sums = [sum(letters[sum(sizes[:i]):sum(sizes[:i+1])]) for i in range(k)]
            balanced += int(not any(sums))
        assert balanced == prod(0 if m % 2 else comb(m, m//2) for m in sizes)
        print(sizes, 3**k, 16*3**k, balanced*3**k, (16-balanced)*3**k)


def kron(A, B):
    return [[x*y for x in a for y in b] for a in A for b in B]


def square(v):
    return sum((-1)**i.bit_count()*x*y for i, (x, y) in enumerate(zip(v, reversed(v))))


def ellipsoid(forms):
    # Use z = (b + i sqrt(D))/c. Positive integral matrix
    # [[c,-b],[-b,a]] = U^t diag(c^2,D) U / c^3, U = [[c,-b],[0,c]].
    # The tensor Hodge metric divides the product by sqrt(prod D).
    U, diag, d, s = [[1]], [1], 1, 1
    for a, b, c in forms:
        D = a*c-b*b
        U = kron(U, [[c, -b], [0, c]])
        diag = [x*y for x in diag for y in (c*c, D)]
        d, s = d*D, s*c
    limit = isqrt(4*d*s**6)
    n = len(diag)
    rows = [[(j, x) for j, x in enumerate(row) if j > i and x]
            for i, row in enumerate(U)]
    v = [0]*n
    found = set()

    def visit(i, budget):
        if i < 0:
            # Q(v)=2 and Hodge metric <=2 imply self-duality.
            if square(v) == 2:
                assert not budget and limit**2 == 4*d*s**6
                found.add(tuple(v))
            return
        b = sum(x*v[j] for j, x in rows[i])
        radius = isqrt(budget//diag[i])
        for x in range(-((radius+b)//s), (radius-b)//s+1):
            v[i] = x
            visit(i-1, budget-diag[i]*(s*x+b)**2)
    visit(n-1, limit)
    return found


def predicted(forms):
    # In the reduced region the only translated axis is the imaginary axis.
    for a, b, c in forms:
        assert 2*abs(b) <= c <= a
    if any(b for _, b, _ in forms):
        return set()
    found = set()
    n = 2**len(forms)
    for i, word in enumerate(product([0, 1], repeat=len(forms))):
        left = prod((a, c)[j] for j, (a, b, c) in zip(word, forms))
        right = prod((c, a)[j] for j, (a, b, c) in zip(word, forms))
        if left == right:
            v = [0]*n
            v[i], v[n-1-i] = 1, (-1)**sum(word)
            found.update([tuple(v), tuple(-x for x in v)])
    return found


def check(samples):
    count = total = off = 0
    for forms in samples:
        v = ellipsoid(forms)
        assert v == predicted(forms), forms
        total += len(v)
        off += any(b for _, b, _ in forms)
        count += 1
    print(count, "centers,", off, "off-axis,", total, "minimum labels")


if __name__ == "__main__":
    components()
    pool = [(1, 0, 1), (2, 0, 1), (3, 0, 1), (4, 0, 1),
            (3, 0, 2), (2, 1, 2), (3, -1, 2), (5, 1, 4)]
    check(combinations_with_replacement(pool, 4))
    check([tuple([p]*6) for p in (pool[0], pool[5], pool[6])])
