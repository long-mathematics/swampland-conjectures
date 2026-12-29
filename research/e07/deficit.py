"""Exhaust the local word tests one and two ranks below maximal."""
from itertools import combinations_with_replacement
from links import polygons, dihedral


def pairs(d, chamber, i, j):
    D = d + sum(x for k,x in enumerate(chamber) if k not in (i,j))
    assert D in (7,8,9)
    a, b = chamber[i], chamber[j]
    return {v for w in polygons(D) for v in dihedral(w) if v[:2] == (a,b)}


def verify(h, r):
    d = 11-r-h
    assert d >= 3
    def tag(osc, extras):
        return ('M' if osc else 'P') + (''.join(map(str,extras)) or '0')
    types = {}
    for s in (0,1):
        for w in combinations_with_replacement(range(1,h+2),r-s):
            if sum(x-1 for x in w) > h:
                continue
            a = w + (0,)*s
            if any(not pairs(d,a,i,j) for i in range(r-s) for j in range(i+1,r) if not s or j==r-1):
                continue
            types[tag(s, [x for x in w if x > 1])] = a
    # On mixed chambers crossing off the oscillator, take the union of
    # the two allowed colors. Projected words can impose further restrictions.
    table = {
        1:{'P0':{1:{2}}, 'P2':{1:{0},2:{1}}, 'M2':{1:{1},2:{2},0:{0,1}}},
        2:{'P3':{1:{0},3:{3}}, 'M3':{1:{1},3:{3},0:{0,1}},
           'P2':{1:{2},2:{0}}, 'P22':{1:{0},2:{1}},
           'M0':{1:{1},0:{2}}, 'M22':{1:{1},2:{2},0:{0,1}}}
    }[h]
    assert set(table) == set(types)
    for name,a in types.items():
        for i,x in enumerate(a):
            if x and 0 in a:
                fits = pairs(d,a,i,r-1)
                assert {w[2] for w in fits} == {x}
                assert {(w[-1] == 0) != (w[3] == 0) for w in fits} == {x != 2 and name != "M0"}
                continue
            fits = [{w[2] for w in pairs(d,a,i,j)} for j,y in enumerate(a) if j != i]
            assert set.intersection(*fits) == table[name][x]
    print('d',d,'rank',r,'types',*sorted(types))


if __name__ == '__main__':
    for deficit in (1,2):
        for rank in range(deficit+2, 9-deficit):
            verify(deficit,rank)
