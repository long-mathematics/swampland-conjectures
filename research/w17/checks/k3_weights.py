"""Finite checks for the geometric T4 theorem. All conformal weights in 72nds."""
from collections import Counter
from itertools import product, combinations

labels = range(4)
digits = tuple(product(labels, repeat=4))
D = tuple(v for v in digits if sum(v) % 2 == 0)


def sign(a):
    return (a > 0) - (a < 0)


def hamilton(a, b):
    """Signed basis quaternion multiplication on +/- 1,2,3,4 = 1,i,j,k."""
    i, j = abs(a) - 1, abs(b) - 1
    s = 1 if not i or not j or (j - i) % 3 == 1 else -1
    return sign(a*b)*s*(1 + (i ^ j))


def cycle(a):
    return sign(a)*(2 + (abs(a) - 1) % 3) if abs(a) > 1 else a


def apply(g, a):
    x, y, m = g
    for _ in range(m):
        a = cycle(a)
    return hamilton(hamilton(1+x, a), 1+y)


def normal(vector):
    return tuple(sign(vector[0])*x for x in vector)


def multiply(g, h):
    a, b, i = g
    c, d, j = h
    for _ in range(i):
        c, d = cycle(c+1)-1, cycle(d+1)-1
    return a ^ c, b ^ d, (i+j) % 3


def gauge_group():
    group = tuple(product(labels, labels, range(3)))
    basis = tuple(range(1, 5))
    e = (0, 0, 0)
    cols = {g: tuple(apply(g, a) for a in basis) for g in group}
    assert len(set(map(normal, cols.values()))) == 48
    for g, h in product(group, repeat=2):
        assert normal(tuple(apply(g, a) for a in cols[h])) == normal(cols[multiply(g, h)])
    # Trace norms test scalar centralizer on W. Verify lifts, rotations,
    # number of conjugacy packets, and fixed translations.
    def tr(g):
        return sum(sign(b) for a, b in zip(basis, cols[g]) if a == abs(b))
    assert sum(tr(g)**2 for g in group if not g[2]) == 16
    for g in group:
        if not g[2] and g != e:
            assert tr(g) == 0 and multiply(g, g) == e
            assert tuple(apply(g, b) for b in cols[g]) in (basis, tuple(-a for a in basis))
        if g[2]:
            assert multiply(multiply(g, g), g) == e
            assert abs(tr(g)) == 1
            assert sum(multiply(h,g) == multiply(g,h) for h in group) == 3
    assert [r for r in range(3) if (8*r-2) % 6 == 0] == [1]
    # Only the extra central sign on an order-four SO lift permits a
    # level-matched inversion. Shifts expressed in quarters.
    for v in [(2,)*r+(0,)*(4-r) for r in range(5)] + [(1,-1,1,-1)]:
        for extra in (0, 4):
            w = list(v*4)
            w[0] += extra
            matched = (sum(x*x for x in w)-8) % 16 == 0
            assert matched == (abs(v[0]) == 1 and extra == 4)
            if matched:
                assert sum(w) % 8 == 4


def rows():
    # In sixths. Any row minimum has range <= 1, hence these boxes
    # contain all minimizers in the four residue representatives.
    out = {}
    for half in (0, 3):
        shift = (half, half, half+2, half-2)
        for r in labels:
            hist = Counter()
            for coeffs in product(range(-2, 3), repeat=4):
                v = [6*x+y for x,y in zip(coeffs, shift)]
                if sum(v) == 6*r:
                    hist[sum(x*x for x in v)] += 1
            out[half, r] = hist
            assert min(hist)-9*r*r == (8,11,20,11)[(r+2*(half//3)) % 4]
    return out


def excess(q):
    o = sum(x % 2 for x in q)
    z = sum(x % 4 == 0 for x in q)
    return 32+3*o+12*min(z, 4-o-z)


def roots():
    for i, j in combinations(labels, 2):
        for s, t in product((-1,1), repeat=2):
            yield tuple(s*(k == i)+t*(k == j) for k in labels)


def weights():
    out = rows()
    hist = Counter()
    for q in D:
        E = excess(q)
        assert E == min(sum(min(out[h,r])-9*r*r for r in q) for h in (0,3))
        mu = 9*sum(x*x for x in q)+E-56
        assert mu % 24 == 0
        assert mu <= 9*sum(x*x for x in q)
        if E == 56:
            assert sorted(q) == [0,0,2,2]
        else:
            # Independent of chamber, every root step increasing norm by
            # at least two raises the minimal shifted gauge dimension.
            for a in roots():
                assert 18+excess(tuple(x+y for x,y in zip(q,a))) > E
        hist[E] += 1
    assert hist == {32:2, 38:48, 44:24, 50:48, 56:6}
    # Test signs, dominance and norms in the untwisted equality construction.
    for q in product(range(0,13,2),repeat=4):
        if excess(q) != 56 or tuple(sorted(q, reverse=True)) != q:
            continue
        for eps in (-1,1):
            v = q[:3]+(eps*q[-1],)
            for B in combinations(labels,2):
                cols = [tuple(sign(x)*(abs(x)//4+(x%4==2 and a in B)) for x in v)
                        for a in labels]
                assert all(b[0]>=b[1]>=b[2]>=abs(b[3]) for b in cols)
                assert tuple(map(sum,zip(*cols))) == v
                assert 4*sum(x*x for b in cols for x in b) == sum(x*x for x in q)+8
    return hist


def light():
    # Direct coefficient extraction at h=7/9. Include two 1/3 oscillators.
    states = Counter()
    for h in (0,3):
        row = Counter()
        for c in product(range(-2,3),repeat=4):
            v = tuple(6*x+h+y for x,y in zip(c,(0,0,2,-2)))
            n = sum(x*x for x in v)
            if n <= 56:
                row[sum(v)//6,n] += 1
        part = {((),0):1, ((),24):2}
        for _ in labels:
            nxt = Counter()
            for (a,b),k in part.items():
                for (r,n),m in row.items():
                    if b+n <= 56:
                        nxt[a+(r,),b+n] += k*m
            part = nxt
        states.update({q:k for (q,n),k in part.items() if n == 56 and sum(q)%2 == 0})
    assert states == Counter({**{q:1 for q in roots()}, (0,0,0,0):6})
    assert 9*sum(states.values())+2-28+29 == 273


if __name__ == "__main__":
    gauge_group()
    print("48 affine operations. Excess distribution:", sorted(weights().items()))
    light()
    print("One adjoint and two singlets per fixed point. D4 chamber checks pass.")
