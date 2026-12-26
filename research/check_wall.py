"""Exact verification of the signed W24 balanced-fibre wall theorem.
Only the cohomological network model is tested. Standard library only.
"""
from collections import Counter
from itertools import product

sites = list(product(range(3), repeat=3))

def cen(n):
    return (n + 1) % 3 - 1

def value(row, f):
    a,b,c = row
    i,j,_ = f
    return cen(a+b*i+c*j)

def build(w, delta):
    a,b,c = w
    if c:
        rows = [w]
    elif a or b:
        rows = [(0,0,1),(a,b,-1)]
    else:
        rows = []
    sheets = []
    for idx,row in enumerate(rows):
        for orientation in (-1,1):
            plane = {f for f in sites if value(row,f)==orientation}
            assert len(plane)==9
            ends = {f:-orientation*cen(f[0]-1+delta) for f in plane}
            if idx==0 and a and b==c==0:
                for f in plane:
                    if value(rows[1],f)==orientation:
                        ends[f] *= -2
            assert sum(ends.values())==0
            sheets.append((orientation,ends))
    targets = []
    cost = 0
    for f in sites:
        assert cen(sum(s for s,p in sheets if f in p))==value(w,f)
        t = cen(f[0]-1+delta)
        for s,p in sheets:
            if f in p:
                assert (p[f]+s*t)%3==0
        net = sum(p.get(f,0) for s,p in sheets)
        target = cen(-value(w,f)*t)
        assert cen(net)==target
        targets.append(target)
        cost += abs(net)
    return cost,targets

def optimum(targets,upper):
    # Dynamic programming over every integral lift with cost <= upper.
    dp = {0:0}
    for r in targets:
        new = {}
        for total,cost in dp.items():
            for z in range(-upper+cost,upper-cost+1):
                if (z-r)%3==0:
                    new[total+z] = min(new.get(total+z,upper+1),cost+abs(z))
        dp=new
    return dp[0]

for delta in range(3):
    hist = Counter()
    for w in product(range(3),repeat=3):
        cost,targets = build(w,delta)
        lb=sum(map(abs,targets))+abs(sum(targets))//3
        assert cost==lb==optimum(targets,cost), (w,delta)
        hist[cost]+=1
    assert hist=={0:1,12:22,18:2,24:2}
    print('delta',delta,'minimum wall multiplicities',dict(sorted(hist.items())))
