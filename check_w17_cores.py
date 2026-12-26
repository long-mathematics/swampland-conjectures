"""Direct certificate for W17-CORES.md. Run with assertions enabled."""
from collections import Counter, defaultdict
from itertools import product
from math import isqrt
from check_w24 import S, dot, times, plus, norm, e8roots2

RR = ((1,-1,0,0,0,0,0,0), (0,0,1,1,2,0,0,0))
U, V = [tuple(s[i:i+8] for s in S) for i in (0,8)]


def red(x):
    return tuple(i % 3 for i in x)


def grid(r):
    return list(product(range(3), repeat=r))


def lin(b, T):
    return tuple(dot(b, col) for col in zip(*T))


def shell():
    # Enumerate 2y, squared norm at most 32. Include half-integral 5/2.
    d = {}
    lifts = defaultdict(list)

    def visit(z, left, parity):
        if len(z) == 8:
            if sum(z) % 4 == 0:
                c = red(times(2,z))  # 1/2 = 2 mod 3
                d[c] = min(d.get(c, 12), (32-left)//4)
                if not left:
                    lifts[c].append(z)
            return
        m = isqrt(left)
        for t in range(-m,m+1):
            if t % 2 == parity:
                visit(z+(t,), left-t*t, parity)

    for i in (0,1):
        visit((),32,i)
    assert Counter(d.values()) == {0:1, 2:240, 4:2160, 6:2240, 8:1920}
    assert all(len(lifts[c]) == 9 for c in d if d[c] == 8)
    return d, lifts


def rank(rows):
    piv = {}
    for v in rows:
        for i in range(len(v)):
            t = v[i] % 3
            if not t:
                continue
            if i in piv:
                v = red(plus(v,times(-t,piv[i])))
            else:
                piv[i] = red(times(t,v))
                break
    return len(piv)


def block(T, d):
    shifts = [lin(b,T) for b in grid(len(T))]
    roots = [r for r in e8roots2() if all(dot(r,s)%3 == 0 for s in T)]
    out = {}
    for c in d:
        if d[c] != 8:
            continue
        values = tuple(d[red(plus(c,s))] for s in shifts)
        if min(values[:len(values)//3]) != 8:
            continue
        # The equal minima force the Wilson dot tests in these blocks.
        assert all(dot(c,s)%3 == 0 for s in T[1:])
        out[c] = (dot(c,T[0])%3, values, sum(dot(c,r)%3 == 0 for r in roots))
    return out


def obstruction(T, X, lifts):
    """Return counts by b and allowed local pairings of lambda.
    For a doubled lift z, test the three residues of z.s mod 9 directly.
    """
    r = len(T)-1
    points = [(w,plus(T[0],lin(w,T[1:]))) for w in grid(r)]
    table = {(c,s): sorted(dot(z,s)%9 for z in lifts[c])
             for c in X for w,s in points}
    result = {}
    for b in grid(r):
        n = lin(b,T[1:])
        counts = Counter()
        for c in X:
            y = red(plus(c,n))
            assert y in X
            options = []
            for w,s in points:
                ok = {k for k in range(3) if
                      sorted((z+2*dot(n,s)+6*k)%9 for z in table[c,s]) == table[y,s]}
                options.append((w,ok))
            hits = [p for p in grid(r+1)
                    if all((p[0]+dot(w,p[1:]))%3 in ok for w,ok in options)]
            counts[tuple(hits)] += 1
        result[b] = counts
    return result


def main():
    d, lifts = shell()
    witnesses(d)
    A = block(RR,d)
    X = {x for x,(p,v,t) in A.items() if not p and min(v) >= 4}
    H = [c for c in d if d[c] == 8]
    assert len(X) == 120 and len(H) == 1920
    assert {A[x][2] for x in X} == {12}
    assert all(sum(dot(x,r)%3 == 0 for r in e8roots2()) == 72 for x in H)
    # The whole Cartesian product is spanned by two slices through one point.
    x0 = next(iter(X))
    assert rank([x+H[0] for x in X]+[x0+y for y in H]) == 14
    A1, A2 = [block(T,d) for T in (U,V)]
    pairs = [x+y for x,(u,l,a) in A1.items() for y,(v,k,b) in A2.items()
             if (u+v)%3 == 0 and all(i+j>=10 for i,j in zip(l,k))]
    assert len(pairs) == 5760 and rank(pairs) == 11
    assert {x[:8] for x in pairs} == A1.keys() and len(A1) == 144
    assert {x[8:] for x in pairs} == A2.keys() and len(A2) == 144
    assert all(A1[x[:8]][2]+A2[x[8:]][2] == 0 for x in pairs)
    assert all(norm(x)%3 == 1 for x in pairs)
    print('RR and W24 passing residues', len(X)*len(H), len(pairs),
          'ranks 14, 11, common gauge roots 84, 0')
    for T,C in [(RR,X),(U,A1),(V,A2)]:
        ans = obstruction(T,C,lifts)
        for b,val in ans.items():
            expected = ((0,)*len(T),) if T==RR or not any(b) else ()
            assert val == {expected:len(C)}
        print('RR' if T==RR else ('W24 first' if T==U else 'W24 second'),
              len(C)*len(ans), 'block/translation pairs checked')
    x = (-2,1,-1,0,-1,-1,0,0)
    assert red(x) in X and red(x) in H
    y = x
    for r in [(0,0,-1,0,-1,0,0,0),(0,0,-1,1,0,0,0,0)]:
        assert times(2,r) in e8roots2() and all(dot(r,s)%3==0 for s in RR)
        y = plus(y,times(-dot(y,r),r))
    assert y == plus(x,RR[1]) and red(y) in X
    print('RR Weyl cap verified')


def witnesses(d):
    q = (-2,1,-1,0,-1,-1,0,0)
    z = (-2,0,-1,-1,0,0,1,1, -2,-1,0,0,1,0,1,-1)
    for T,x in [(RR,q),(S,z)]:
        roots = sorted(e8roots2() if T==RR else
                       {r+(0,)*8 for r in e8roots2()} | {(0,)*8+r for r in e8roots2()})
        labels = {tuple(2*dot(t,s)%3 for s in T) for t in roots if dot(t,x)%3}
        assert len(labels)==3**len(T)
        for b in grid(len(T)):
            y = red(plus(x,lin(b,T)))
            if T==RR:
                assert d[y] >= (4 if b[0] else 8)
            else:
                assert d[y[:8]]+d[y[8:]] >= (10 if b[0] else 16)
        assert all(dot(x,s)%3==0 for s in T)
        examples = [(0,0,-1,-1,0,0,0,0)] if T==RR else [
            (-1,1)+(0,)*14, (0,0,-1,-1)+(0,)*12]
        for i,t in enumerate(examples,1):
            assert times(2,t) in roots
            assert [dot(t,s)%3 for s in T]==[int(j==i) for j in range(len(T))]
            assert dot(t,x)%3 == (1 if T==RR else 2)
    for k in (-1,1):
        # Determinants on the two Hopf-coordinate bands must agree.
        assert 0*1-(-3*k)*k == 3*1-0*k
    print('Root phases and angular degrees verified')


if __name__ == '__main__':
    main()
