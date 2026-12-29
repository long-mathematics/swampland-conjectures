"""Supply rational witnesses for all 51 arithmetic supports.

The first n coordinates are logarithms of unit-degree monomial factors.
The other directions, if present, are spectators. All have metric I/2.
The columns are k*K for KK and 2*S for the oscillator.
"""
from fractions import Fraction as Q
from itertools import combinations
from frames import Flow, support


def seeds():
    yield 1, [], (2,)
    yield 4, [], (1,1,1,1)
    yield 3, [(1,(1,1,1))], None
    yield 2, [(1,(1,1,1)),(1,(1,1,-1))], None
    # Lines of the Fano plane.
    yield 7, [(1,tuple(int((x-y)%7 in (0,1,3)) for x in range(7)))
              for y in range(7)], None
    # Vertex-edge incidence of a tetrahedron.
    edges = tuple(combinations(range(4),2))
    yield 6, [(1,tuple(int(i in e) for e in edges)) for i in range(4)], None
    # Three pairs with opposite components in the three spectator axes.
    for n in (3,4):
        cols = []
        for i in range(3):
            for sign in (-1,1):
                v = tuple(int((j!=i) if n==3 else (j==i or j==3)) for j in range(n))
                tail = tuple(sign*int(j==i) for j in range(3))
                cols.append((1,v+tail))
        if n == 4:
            cols.append((1,(1,1,1,0,0,0,0)))
        yield n, cols, None
    yield 5, [(1,(1,1,0,0,1)),(1,(0,0,1,1,1))], (1,1,1,1,0)
    yield 5, [(1,(1,1,1,0,0,0)), (2,(1,0,1,2,1,1)),
              (2,(0,1,1,1,2,-1))], (1,1,0,1,1,0)


def dot(v,w):
    assert len(v)==len(w)
    return sum(a*b for a,b in zip(v,w))/2


def realize(f,n,cols,osc):
    if f.n != n or f.mixed != (osc is not None):
        return False
    remaining = list(cols)
    K = []
    for k,x in zip(f.k,f.weights):
        blocks = []
        size = 0
        for v,col in list(remaining):
            if Q(sum(col[:n]),v)==x and size+v<=k:
                blocks.append(col)
                remaining.remove((v,col))
                size += v
        if size != k:
            return False
        K.append(tuple(Q(sum(row),k) for row in zip(*blocks)))
    if remaining:
        return False
    marks = list(K)
    if f.mixed:
        marks.append(tuple(Q(v,2) for v in osc))
    u = tuple(Q(2 if i<n else 0) for i in range(len(marks[0])))
    assert dot(u,u) == 2*n
    c,c0 = f.coefficients()
    coeffs = c+((c0,) if f.mixed else ())
    assert all(y>0 for y in coeffs)
    assert tuple(sum(x*y for x,y in zip(row,coeffs)) for row in zip(*marks)) == u
    for i,v in enumerate(marks):
        assert dot(u,v)==(f.weights[i] if i<len(K) else f.s)
        for j,w in enumerate(marks):
            assert dot(v,w)==Q(1,2)+(Q(1,f.k[i]) if i==j and i<len(K) else 0)
        assert all((z*(f.k[i] if i<len(K) else 2)).denominator==1 for z in v[:n])
    return True


if __name__=="__main__":
    rows = list(support())
    assert len(rows)==51
    for f in rows:
        assert sum(realize(f,*seed) for seed in seeds())==1, f
    print("Monomial witnesses",len(rows),"including every splitting")
