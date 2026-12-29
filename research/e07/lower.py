"""All rank-two words via exact imaginary quadratic products."""
from collections import defaultdict, Counter
from functools import cache
from links import canon, polygons, root, valid


def buckets(d):
    m = d-2
    classes = defaultdict(list)
    for x in range(11-d):
        for y in range(x,11-d):
            if valid(d,x,y):
                p, q = (x*y,m*(m+x+y)) if x*y else (x+y,m)
                k, s = root(p*q)
                classes[k].append(((x,y),p-q,2*s))
    return classes


def options(k, edges):
    def grow(multiset, start, a, b, wraps):
        # positive double angles under pi. Cross the positive axis at most once.
        if wraps == 2:
            if b == 0 and a > 0:
                yield 8,multiset
            return
        if b == 0 or (k == 1 and a == 0):
            units = 4*wraps + ((0 if a > 0 else 2) if b == 0 else (1 if b>0 else 3))
            yield units, multiset
        for i in range(start, len(edges)):
            e,c,f = edges[i]
            u,v = a*c-b*f*k, a*f+b*c
            yield from grow(multiset+(e,),i,u,v,wraps+int(b < 0 and v >= 0))
    yield from grow((),0,1,0,0)


def closed_bags(d):
    choices = [list(options(k,edges)) for k,edges in buckets(d).items()]
    def rec(i,left,edges,odd):
        if left == 0:
            if not odd:
                yield edges
            return
        if i == len(choices):
            return
        for u, es in choices[i]:
            if u <= left:
                parity=odd
                for x,y in es:
                    parity ^= (1<<x) ^ (1<<y)
                yield from rec(i+1,left-u,edges+es,parity)
    yield from rec(0,8,(),0)


def circuits(edges):
    counts = Counter(edges)
    adj = defaultdict(set)
    for x,y in counts:
        adj[x].add(y)
        adj[y].add(x)
    first = min(adj)
    def extend(w):
        x = w[-1]
        if len(w) == len(edges)+1:
            if x == first and w[1] <= w[-2]:
                y = w[:-1]
                if y == canon(y):
                    yield y
            return
        for y in adj[x]:
            e = min(x,y),max(x,y)
            if counts[e]:
                counts[e]-=1
                yield from extend(w+(y,))
                counts[e]+=1
    yield from extend((first,))


@cache
def all_polygons(d):
    return frozenset(w for bag in closed_bags(d) for w in circuits(bag))


if __name__ == '__main__':
    for d in range(9,2,-1):
        W=all_polygons(d)
        if d>=6:
            assert W == polygons(d)
        print(d, len(W), sorted(Counter(map(len,W)).items()),flush=True)
