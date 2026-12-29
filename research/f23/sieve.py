"""Exact interval sieve for a=m^6. All computations are integral."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from math import prod
from trace import sieve_row, rows, prime_list


def partial(conditions, M):
    # Each term contributes its specified residue at one prime and
    # zero at the other primes. Reduce after each extension.
    acc = [0]
    for p, residues in conditions:
        step = M//p * pow(M//p, -1, p)
        inc = [(x*step) % M for x in residues]
        acc = [(a+b) % M for b in inc for a in acc]
    return acc


def small_sums(conditions, H):
    """All |a|<=H in prescribed residue lists, M>2H."""
    M = prod(p for p, _ in conditions)
    assert M > 2*H
    indices = sorted(conditions, key=lambda r: -len(r[1]))
    left, right = [], []
    x, y = 1, 1
    for r in indices:
        if x <= y:
            left.append(r)
            x *= len(r[1])
        else:
            right.append(r)
            y *= len(r[1])
    if x > y:
        left, right = right, left
    A = partial(left, M)
    B = sorted(partial(right, M))
    for x in A:
        # 0 <= x+y < 2M. Only 0,M,2M can be within H of it.
        for m in (0, M, 2*M):
            mid = m-x
            if mid+H < B[0] or mid-H > B[-1]:
                continue
            i = bisect_left(B, mid-H)
            j = bisect_right(B, mid+H, lo=i)
            for y in B[i:j]:
                yield y-mid


def fits(a, checks):
    h = 0
    for p, row in checks:
        g = row[a % p]
        if g:
            if h and h != g:
                return False
            h = g
    return True


def solve(primes, extra, H, verbose=False):
    assert len(set(primes)) == len(primes)
    table = [(p, sieve_row(p)) for p in primes]
    checks = [(p, sieve_row(p)) for p in extra]+table
    zero = {p: [i for i,h in enumerate(row) if not h] for p,row in table}
    hits = defaultdict(dict)
    for p, row in table:
        for i, h in enumerate(row):
            if h:
                hits[h].setdefault(p, []).append(i)
    # A survivor either has at most one nonzero test or all its
    # nonzero tests have the same value h appearing in >=2 rows.
    def cases():
        for drop in primes:
            yield -drop, [(p,zero[p]) for p in primes if p != drop]
        for h, nonzero in hits.items():
            if len(nonzero) >= 2:
                yield h, [(p,zero[p]+nonzero.get(p,[])) for p in primes]

    result = set()
    n = count = 0
    for name, conditions in cases():
        n += 1
        temp = 0
        for a in small_sums(conditions, H):
            assert abs(a) <= H
            temp += 1
            if fits(a, checks):
                result.add(a)
        count += temp
        if verbose:
            print(name, temp, sorted(result), flush=True)
    print("Cases and tested candidates with multiplicity:", n, count)
    return sorted(result)


def test():
    # Independent exhaustive comparison for a short interval.
    ps = [5,7,11,13,17,19]
    H = 5000
    for qs in ([], [23,29,31]):
        got = solve(ps, qs, H)
        tab = [(p, sieve_row(p)) for p in ps+qs]
        expected = [a for a in range(-H,H+1) if fits(a, tab)]
        assert got == expected


def target():
    return sorted([0, 6**6]+[int(6**6/u) for u in rows.values()])


primary = [31,67,43,79,97,103,107,127,137,181,193,211,229,277,331,
           241,271,283,307,313,227]
alternate = [31,67,79,97,103,107,127,137,181,193,211,229,277,331,
             337,379,397,409,151,157]


if __name__ == '__main__':
    import sys
    test()
    for ps in ([primary,alternate] if '--repeat' in sys.argv else [primary]):
        result=solve(ps,prime_list(67),10**36,verbose='--verbose' in sys.argv)
        print("Survivors including the singular value:",result)
        assert result == target()
