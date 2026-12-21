#!/usr/bin/env python3
"""Recheck fixed witnesses with the alternate W24 Weyl/DP implementation.
No import of check_w17_inflow or check_w24. Standard library, without -O.
"""
from itertools import product, combinations
from fractions import Fraction as F
import audit_w24_independent as alt

WITNESSES = {
(0, 0, 0): (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
(0, 0, 1): (2, -2, -2, 2, 2, 2, -2, -2, -2, -2, 2, 2, 2, 2, -2, -2),
(0, 0, 2): (1, -1, 1, 1, 1, 1, -1, -3, 0, -2, 2, 0, 2, 0, -2, 0),
(0, 1, 0): (4, 0, 0, 0, 0, 0, 0, -4, -2, 2, -2, 2, 2, 2, -2, -2),
(0, 1, 1): (2, 0, 2, 0, 0, -2, 0, -2, 0, -2, 2, 0, 0, 2, 0, -2),
(0, 1, 2): (1, 1, 1, -1, -1, -3, 1, 1, 0, 0, 0, 0, -2, 2, 2, -2),
(0, 2, 0): (2, 0, 2, 0, 0, -2, 0, -2, 0, 2, -2, 0, 2, 0, -2, 0),
(0, 2, 1): (-1, -1, 3, 1, 1, -1, -1, -1, -2, 2, -2, 2, 0, 0, 0, 0),
(0, 2, 2): (4, 0, 0, 0, 0, -4, 0, 0, 2, -2, 2, -2, 2, 2, -2, -2),
(1, 0, 0): (1, 1, 1, -1, -1, -3, 1, 1, 0, 0, 0, 0, 2, -2, -2, 2),
(1, 0, 1): (-1, 1, -1, -1, -1, -1, 1, 3, 2, 0, 0, -2, 0, -2, 0, 2),
(1, 0, 2): (1, -1, 1, 1, 1, 1, -1, -3, 0, 2, -2, 0, 2, 0, -2, 0),
(1, 1, 0): (4, 0, 0, 0, 0, 0, 0, -4, 0, 0, 0, 0, 4, 0, -4, 0),
(1, 1, 1): (2, 0, -2, 0, 0, 2, 0, -2, 2, 0, 0, -2, 2, 0, -2, 0),
(1, 1, 2): (1, 1, 1, -1, -1, 1, 1, -3, 0, 0, 0, 0, -2, 2, 2, -2),
(1, 2, 0): (4, 0, 0, 0, 0, 0, 0, -4, 2, 2, -2, -2, -2, 2, 2, -2),
(1, 2, 1): (2, 2, -2, -2, -2, 2, 2, -2, 2, -2, 2, -2, -2, 2, 2, -2),
(1, 2, 2): (-2, 0, 2, 0, 0, 2, 0, -2, 0, -2, 2, 0, 0, -2, 0, 2),
(2, 0, 0): (3, 1, -1, -1, -1, -1, 1, -1, 0, 0, 0, 0, 2, 2, -2, -2),
(2, 0, 1): (-1, 1, 3, -1, -1, -1, 1, -1, 0, 2, -2, 0, -2, 0, 2, 0),
(2, 0, 2): (1, -1, 1, 1, 1, 1, -1, -3, -2, 0, 0, 2, 0, 2, 0, -2),
(2, 1, 0): (4, 0, 0, 0, 0, 0, 0, -4, -2, -2, 2, 2, 2, 2, -2, -2),
(2, 1, 1): (2, 0, 2, 0, 0, -2, 0, -2, 2, 0, 0, -2, 2, 0, -2, 0),
(2, 1, 2): (1, 1, 1, -1, -1, 1, 1, -3, 2, -2, 2, -2, 0, 0, 0, 0),
(2, 2, 0): (4, 0, 0, 0, 0, -4, 0, 0, 2, -2, 2, -2, -2, 2, 2, -2),
(2, 2, 1): (-1, -1, 3, 1, 1, -1, -1, -1, -2, -2, 2, 2, 0, 0, 0, 0),
(2, 2, 2): (-2, 0, 2, 0, 0, 2, 0, -2, 0, 2, -2, 0, 0, -2, 0, 2),
}

def check():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    assert set(WITNESSES)==set(product(range(3),repeat=3))
    roots = alt.e8roots()
    unbroken = [v for r in roots for v in (r+alt.Z,alt.Z+r)
                if all(alt.dot(v,s)%6==0 for s in alt.S)]
    assert len(unbroken)==12
    xs = []
    for i,j in product(range(3),repeat=2):
        sh = tuple(a+i*b+j*c for a,b,c in zip(*alt.S))
        first,second = (alt.block_min(part)[1] for part in (sh[:8],sh[8:]))
        ws = sorted(a+b for a,b in product(first,second) if sum(a+b)==0)
        if len(ws)>3:
            ws = min(t for t in combinations(ws,3) if not any(map(sum,zip(*t))))
        assert len(ws)==3
        xs.extend(tuple(F(y,2) for y in w) for w in ws)
    assert len(xs)==27 and not any(map(sum,zip(*xs)))
    # Each exceptional generator has cube 9. Work in rational exceptional
    # coordinates for the actual Cartan components c=-X/3.
    columns = [tuple(-u/3 for u in col) for col in zip(*xs)]
    left = tuple(map(sum,zip(*columns[:8])))
    right = tuple(map(sum,zip(*columns[8:])))
    def triple(d,e,f):
        return 9*sum(a*b*c for a,b,c in zip(d,e,f))
    for key,m in WITNESSES.items():
        assert all(alt.dot(m,r)==0 for r in unbroken)
        assert sum(m[:8])==sum(m[8:])==0
        assert all(alt.dot(m[:8],r)%4==alt.dot(m[8:],r)%4==0 for r in alt.simple)
        assert tuple(alt.dot(m,s)%3 for s in alt.S)==key
        d = tuple(-alt.dot(row,m) for row in zip(*columns))
        assert bool(any(d))==bool(any(key))
        assert triple(d,d,d)==0
        for block in (columns[:8],columns[8:]):
            assert sum(triple(d,v,v) for v in block)==0
        for u,v in product((left,right,d),repeat=2):
            assert triple(d,u,v)==0
        # Evaluate local gauge classes without the norm-12 formula.
        for (i,j,k),x in zip(product(range(3),repeat=3),xs):
            a = alt.norm(x[:8])/2
            b = alt.norm(x[8:])/2
            assert a+b==6 and (a-b)/2==i-1
            assert alt.dot(m,x)%3==(key[0]+i*key[1]+j*key[2])%3
    print("Independent root, flux and intersection audit passed for all 27 witnesses")

if __name__=="__main__":
    check()
