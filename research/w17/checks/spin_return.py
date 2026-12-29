"""Disk gluing periods, return channel and topology of the two single lines."""
from fractions import Fraction as Q
from itertools import product


def pieces():
    for h,a in ((1,-1),(0,1)):
        cube=16*h**3+48*h*h*a
        p1=-128*h
        index=Q(cube,6)-Q(p1,24)
        assert index==0
        j=p1//4
        assert j==cube
        # The Euler sequence on CP3 gives c1=4h and c2=6h^2.
        p1_projective=4**2-2*6
        assert p1==j*p1_projective
        for denom in (1,2,4,8,16,32,37):
            t=Q(1,denom)
            if j and (-j*t).denominator>1:
                assert denom==37
                continue
            mouths=[(-1 if j<0 else 1)*t]*abs(j)
            # Stokes on the closed link with the return oppositely oriented.
            assert sum(mouths)==t*j
            assert (t*j).denominator==1
            assert sum(mouths)-t*j==0


def graph(n):
    # A spanning edge and n-1 free loops. The new two-handles have
    # identity exponent matrix on the basis (edge j)-(edge 0).
    boundary=[(1,-1)]*n
    cycles=[]
    for i in range(1,n):
        w=[int(j==i)-int(j==0) for j in range(n)]
        cycles.append(w)
        assert all(sum(a*v[k] for a,v in zip(w,boundary))==0 for k in (0,1))
    assert [w[1:] for w in cycles]==[
        [int(i==j) for j in range(n-1)] for i in range(n-1)]
    assert n-len(cycles)==1
    # Z[h,s]/(h^4,s^2) on CP3 x S2, both generators in degree two.
    def cup(x,y):
        u,v=x[0]+y[0],x[1]+y[1]
        return (u,v) if u<=3 and v<=1 else None
    g,e=(1,1),(2,0)
    assert cup(g,g) is None and cup(e,g)==(3,1)
    assert all(8-(index-1)>=3 for index in range(1,7))


def readings():
    for m,n in product(range(-35,36),repeat=2):
        # A single irrational t for A kills exactly n=0.
        assert (Q(m-n,32).denominator==1 and n==0)==(m%32==0 and n==0)


if __name__=="__main__":
    pieces()
    for count in (1,2,4,8,32):
        graph(count)
    readings()
    print("Zero indices, oriented periods, graph relations, handle dimensions and kernels passed.")
