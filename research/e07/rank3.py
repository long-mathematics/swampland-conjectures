"""Exact upper bounds from local links and oriented edges of rank-three fans."""
from itertools import product
from collections import defaultdict
from links import rotate, dihedral, canon, show
from lower import all_polygons as polygons


def rot(s, i):
    """Choose a new first neighbor of a rooted record."""
    n, w, b = s
    return n, rotate(w, i), rotate(b, i)


def reverse(s):
    n, w, b = s
    return n, rotate(w[::-1], -1), tuple(rotate(t[::-1], -1) for t in rotate(b[::-1], -1))


def records(d):
    # A link word is always read counterclockwise. At a neighbor its
    # first entry is the center. It then sees the preceding neighbor.
    pool = {0: set(product(range(1,10-d),repeat=4))}
    for n in range(1,10-d):
        pool[n] = set().union(*(dihedral(w) for w in polygons(d+n)))

    def around(n, w):
        choices = [[v for v in pool[x] if v[0] == n and
                    v[1] == w[i-1] and v[-1] == w[(i+1)%len(w)]]
                   for i,x in enumerate(w)]
        if any(not c for c in choices):
            return

        def grow(b):
            if len(b) == len(w):
                if b[-1][-2] == b[0][2]:
                    yield b
                return
            for v in choices[len(b)]:
                if not b or b[-1][-2] == v[2]:
                    yield from grow(b+(v,))

        yield from grow(())

    while True:
        new = {n:{w for w in ws if next(around(n,w),None)}
               for n,ws in pool.items()}
        if new == pool:
            break
        pool = new
    return {(n,w,b) for n,ws in pool.items() for w in ws for b in around(n,w)}


def relations(d):
    """Return every surviving pair of records across a rooted edge."""
    A = records(d)
    candidates = defaultdict(set)
    for t in A:
        k, y, a = t
        candidates[k, y, a[0], a[1], a[-1]].add(t)
    E = set()
    for s in A:
        n, w, b = s
        # At the first neighbor x, the order starts n, left,...,right.
        # At left, x is last when read from n. At right it is second.
        key = w[0], b[0], w, rotate(b[-1], -1), rotate(b[1], 1)
        E.update((s,t) for t in candidates[key])

    while True:
        R = defaultdict(set)
        for s,t in E:
            R[s].add(t)
        # i=+1 gives the next neighbor of s. There, t follows s.
        # i=-1 gives the previous one. There, t precedes s.
        new = {(s,t) for s,t in E if (t,s) in E and
               all(any(rot(u,i) in R[rot(t,-i)] for u in R[rot(s,i)])
                   for i in (-1,1))}
        roots = {s for s,t in new}
        new = {(s,t) for s,t in new if all(rot(s,j) in roots for j in range(len(s[1])))}
        if new == E:
            break
        E = new
    return E


def transitions(d):
    """For d >= 5 each record already has just one successor."""
    E=relations(d)
    R = {s:t for s,t in E}
    assert len(R) == len(E) and all(R[t] == s for s,t in R.items())
    assert all(reverse(s) in R and R[reverse(s)] == reverse(t) for s,t in R.items())
    return R


def components(R):
    rest = set(R)
    while rest:
        seed = min(rest)
        seen, todo = {seed}, [seed]
        while todo:
            s = todo.pop()
            for t in (rot(s,1),reverse(s),R[s]):
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        assert seen <= rest
        rest -= seen
        yield seen


def protected(R):
    """Surviving marked circles by allowed number of consecutive flips."""
    B = {s for s in R if s[0] == 1}
    while True:
        yield B
        C = {s for s in B if all(x or R[rot(R[rot(s,i)],2)] in B
                                for i,x in enumerate(s[1]))}
        if C == B:
            break
        B = C


def report(d):
    R = transitions(d)
    print('d',d,'records',len(R))
    for C in components(R):
        print(' ',len(C),*sorted({str(n)+'/'+show(canon(w)) for n,w,b in C}))
    if d == 5:
        for j, B in enumerate(protected(R)):
            print('flips',j,*sorted({show(canon(w)) for n,w,b in B}))


if __name__ == '__main__':
    for dim in range(8,4,-1):
        report(dim)
