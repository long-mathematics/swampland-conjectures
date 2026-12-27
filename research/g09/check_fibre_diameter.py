"""Reproducible checks for fibre-diameter.tex. Python 3, standard library.

The model is the product of three elliptic periods with imaginary parts
A y, for nonnegative integral A. Enumerate the tensor nilpotents and
independently expand the Hodge polynomial. These tests are finite.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, isqrt

RATES = [(1, 1, 1), (81, 81, 9), (10**50, 10**8, 7),
         (10**120, 10**119, 10**3)]
ORDERS = tuple(permutations(range(3)))


def apply(v, weights):
    # Basis vectors are indexed by the set of already lowered factors.
    result = Counter()
    for mask, value in v.items():
        for j, w in enumerate(weights):
            if w and not mask & (1 << j):
                result[mask | (1 << j)] += value*w
    return result


def degree(weights):
    v = {0: 1}
    d = -1
    while v:
        last = v
        v = apply(v, weights)
        d += 1
    assert d == sum(bool(x) for x in weights)
    c = factorial(d)
    for x in weights:
        c *= x or 1
    assert list(last.values()) == [c]
    return d


def elliptic_models():
    checks = inactive = 0
    for rows in product(range(1, 8), repeat=3):
        supports = [[i for i in range(3) if row & (1 << i)] for row in rows]
        # Independent expansion of product_j sum_{i in support_j} y_i.
        poly = Counter(tuple(word.count(i) for i in range(3))
                       for word in product(*supports))
        for order in ORDERS:
            active = [any(i in S for S in supports) for i in order]
            flags = []
            for k in range(1, 4):
                cols = order[:k]
                d = degree([len(set(cols).intersection(S)) for S in supports])
                flags.append(d)
                assert max(sum(a[i] for i in cols) for a in poly) == d
            jumps = [d - prev for d, prev in zip(flags, [0]+flags)]
            assert min(jumps) >= 0 and sum(jumps) == 3
            assert next(i for i,j in enumerate(jumps) if j) == active.index(True)
            dominant = tuple(jumps[order.index(i)] for i in range(3))
            assert dominant in poly
            # Test the polynomial probe independently of the prefix calculation.
            score = lambda a: sum((3-j)*a[i] for j,i in enumerate(order))
            assert [a for a in poly if score(a) == sum(flags)] == [dominant]
            inactive += int(not active[0])
            for y in RATES:
                selection = dict(zip(order, y))
                t = [sum(selection[i] for i in S) for S in supports]
                largest = y[active.index(True)]
                assert largest <= max(t) <= 3*largest
                actual = t[0]*t[1]*t[2]
                predicted = y[0]**jumps[0]*y[1]**jumps[1]*y[2]**jumps[2]
                assert predicted <= actual <= 27*predicted
                # Rectangular unit-area tori with imaginary periods t_j.
                D2 = sum(Q(a*a+1, 4*a) for a in t)
                lam1_over_4pi2 = Q(1, max(t))
                assert Q(1,4) <= D2*lam1_over_4pi2 <= Q(3,2)
                # The whole max-truncation path, with tied coordinates.
                for k in range(1,4):
                    u = y[k-1]
                    M = y[k] if k < 3 else 1
                    # Exact four times WP speed squared on the moving block.
                    terms = []
                    for S in supports:
                        slope = sum(i in S for i in order[:k])
                        intercept = sum(selection[i] for i in S if i in order[k:])
                        terms.append(Q(slope, slope*u+intercept)**2)
                    err = flags[k-1] - u*u*sum(terms)
                    assert 0 <= err <= Q(12*M, u)
                checks += 1
    print(f"Elliptic tensor models: {7**3} matrices, {checks} ordered rate tests")
    print(f"Inactive fastest coordinate in {inactive} of {7**3*6} sectors")


def simplex_weights():
    # Count integer points in the log simplex, replacing exp(-r) by 2^-r.
    # Direct convolution with/without suppression, independently of the degree rule.
    L = (20, 40, 80, 160)
    count = 0
    for size in range(1, 6):
        for p in range(size+1):
            totals = []
            for n in L:
                coeff = [Q(1)]+[Q()]*n
                for i in range(size):
                    r = Q(1,2) if i < p else Q(1)
                    for j in range(1,n+1):
                        coeff[j] += r*coeff[j-1]
                totals.append(coeff[n])
            if p == size:
                assert all(totals[i+1] < totals[i]/100 for i in range(3))
            else:
                d = size-p-1
                for n, mass in zip(L, totals):
                    assert Q(n**d, factorial(d)) <= mass <= Q(2**p*(n+size)**d, factorial(d))
            count += len(L)
    print(f"Log simplex convolution tests: {count} including empty free blocks")


def sharpness():
    # At imaginary period y the first normalized frequency is 1/sqrt(y)
    # and the radial WP length is sqrt(n)/2 times log(y).
    for n in range(1, 17):
        for y in (1, 4, 10**6, 10**80):
            D2 = Q(n*(y*y+1), 4*y)
            assert Q(n,4) <= D2/y <= Q(n,2)
            assert Q(1, isqrt(y))**2 == Q(1,y)
            assert Q(n,4*y*y) == n * Q(1, 2*y)**2
    print("Diagonal products: sharp normalization checked in dimensions 1 to 16")


if __name__ == "__main__":
    elliptic_models()
    simplex_weights()
    sharpness()
