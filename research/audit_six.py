"""Independent F06 end check, including ties. Standard library only.
Read all 118 six-term supports that passed the charge sieve, get Hall
certificates, match triples of actual coefficients, take rank over Q.
"""
from collections import Counter, defaultdict
from itertools import product
from math import gcd, isqrt
from pathlib import Path

labels = [v for v in product((1,2,3), repeat=6) if sum(v)==10]


def pattern(s):
    loc = {labels[k]: j for j,k in enumerate(s)}
    rows = [dict() for _ in range(91)]
    for i,x in enumerate(labels):
        for j,y in enumerate(labels):
            v = tuple(5-a-b for a,b in zip(x,y))
            if v in loc:
                rows[i][j] = loc[v]
        if x in loc:
            rows[i][90] = rows[90][i] = loc[x]
    return rows


def bound(rows):
    # Breadth-first augmentation. On failure certify the upper bound via Hall.
    matched = {}
    while True:
        reachable = sorted(set(range(91)) - set(matched.values()))
        via = {}
        free = None
        for i in reachable:
            for j in rows[i]:
                if j in via:
                    continue
                via[j] = i
                if j not in matched:
                    free = j
                    break
                reachable.append(matched[j])
            if free is not None:
                break
        if free is None:
            assert len(set(reachable)) == len(reachable)
            assert set(via) == {j for i in reachable for j in rows[i]}
            assert 91-len(reachable)+len(via) == len(matched)
            assert len(set(matched.values())) == len(matched)
            assert all(j in rows[i] for j,i in matched.items())
            return len(matched)
        backward = {i:j for j,i in matched.items()}
        while free is not None:
            i = via[free]
            matched[free] = i
            free = backward.get(i)


def vectors(s, cap, expected_size):
    phases = set()
    for v in product(range(4), repeat=6):
        d = [sum(a*b for a,b in zip(v,labels[i])) for i in s]
        phases.add(tuple((a-d[0])%4 for a in d))
    assert len(phases) == expected_size
    entries = []
    for i in range(6):
        # z=8b, cost |z|^2 / scale is integral by the Newton lemma.
        scale = 1 << (labels[s[i]].count(2)//2)
        n = isqrt((cap-5)*scale)
        choices = []
        for a,b in product(range(-n,n+1),repeat=2):
            cost, rem = divmod(a*a+b*b,scale)
            if rem or not 1 <= cost <= cap-5:
                continue
            roots = [(a,b),(-b,a),(-a,-b),(b,-a)]
            v = tuple(t for p in sorted(phases) for t in roots[p[i]])
            choices.append((cost,(a,b),v))
        entries.append(choices)

    def halves(start,sign):
        for choice in product(*entries[start:start+3]):
            cost = sum(c for c,z,v in choice)
            if cost > cap-3:
                continue
            u,v,w = [t[2] for t in choice]
            key = bytes((sign*(x+y+z))%8 for x,y,z in zip(u,v,w))
            yield key, cost, tuple(t[1] for t in choice)

    left = defaultdict(list)
    for key,c,z in halves(0,1):
        left[key].append((c,z))
    for key,d,w in halves(3,-1):
        for c,z in left.get(key,()):
            if c+d <= cap:
                yield c+d, z+w


def rank(rows,s,z):
    # Multiplication on (1,i,sqrt(2),i sqrt(2)), as a rational operator.
    matrix = [{} for _ in range(364)]
    for i,row in enumerate(rows):
        for j,l in row.items():
            x,y = z[l]
            if 90 in (i,j):
                y = -y
            h = labels[s[l]].count(2)//2
            for a in range(2):
                b = 1-a if h==1 else a
                factor = (2,1)[a] if h==1 else (2 if h==0 else 1)
                for r,part in enumerate(((x,-y),(y,x))):
                    for c,v in enumerate(part):
                        if v:
                            matrix[4*i+2*a+r][4*j+2*b+c] = factor*v
    piv = {}
    for row in matrix:
        while row:
            j = max(row)
            if j not in piv:
                piv[j] = row
                break
            p = piv[j]
            new = {}
            for k in row.keys() | p.keys():
                val = p[j]*row.get(k,0) - row[j]*p.get(k,0)
                if val:
                    new[k] = val
            if new:
                content = gcd(*new.values())
                new = {k: val//content for k,val in new.items()}
            row = new
    assert len(piv)%4 == 0
    return len(piv)//4


if __name__ == "__main__":
    seen = set()
    hist = Counter()
    totals = Counter()
    for line in Path(__file__).with_name('six.txt').read_text().splitlines():
        *s, mult, m, q0 = map(int,line.split())
        assert tuple(s) not in seen and s == sorted(set(s))
        seen.add(tuple(s))
        rows = pattern(s)
        R = bound(rows)
        cap = 5*R//17
        hist[q0] += 1
        if cap < q0:
            continue
        results = Counter()
        for q,z in vectors(s,cap,m):
            r = rank(rows,s,z)
            assert r <= R and 5*r < 17*q
            results[q,r] += 1
        assert min(q for q,r in results) == q0
        print('indices',s,'rank bound',R,'charge cap',cap,'(charge, rank)',dict(results))
        totals.update(results)
    assert hist == {12:4,16:2,18:3,24:109}
    assert totals == {(12,26):96,(12,36):64}
    print('Checked all 118 survivors and all 160 competitive coefficient vectors.')
