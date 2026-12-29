"""Largest gap at a mass cutoff in a two-charge momentum lattice.

Use an integral Gram matrix (A,B;B,C) in a reduced basis and an integral
squared cutoff H. Clear common denominators of Gram entries and H together.
"""
from functools import cmp_to_key
from math import gcd, isqrt


def dot(G,x,y):
    a,b,c=G
    return a*x[0]*y[0]+b*(x[0]*y[1]+x[1]*y[0])+c*x[1]*y[1]


def gap(G,H):
    """Return a signed dot product and endpoints. Angle = atan2(sqrt(det G),dot)."""
    a,b,c=G
    assert 0<=2*b<=a<=c and a>0
    assert H>=c  # the retained lattice spans the plane
    det=a*c-b*b
    choices=[]
    for u in [(1,0),(-2,1),(-1,1),(0,1),(1,1),(-1,2)]:
        norm=dot(G,u,u)
        if norm>H or norm>=4*a:
            continue
        v={0:(0,1),1:(-1,0),2:(0,-1)}[u[1]]
        assert u[0]*v[1]-u[1]*v[0]==1
        for sign in (-1,1):
            t=sign*dot(G,u,v)
            k=(isqrt(norm*H-det)-t)//norm
            w=tuple(sign*y+k*x for x,y in zip(u,v))
            assert dot(G,w,w)<=H
            choices.append((dot(G,u,w),u,w))
    return min(choices)


def exhaustive(G,cap):
    """Directly sort all rays, including those far from the six tested lines."""
    a,b,c=G
    det=a*c-b*b
    # Coordinate bounds from the inverse matrix.
    M,N=isqrt(cap*c//det),isqrt(cap*a//det)
    rays=[(x,y) for x in range(-M,M+1) for y in range(N+1)
          if (y>0 or x>0) and gcd(x,y)==1 and dot(G,(x,y),(x,y))<=cap]
    rays.sort(key=cmp_to_key(lambda x,y:y[0]*x[1]-x[0]*y[1]))
    rays.append((-1,0))
    assert rays[0]==(1,0)
    for H in sorted({dot(G,x,x) for x in rays if dot(G,x,x)>=c}):
        retained=[x for x in rays if dot(G,x,x)<=H]
        values=[]
        for u,v in zip(retained,retained[1:]):
            assert u[0]*v[1]-u[1]*v[0]==1
            values.append(dot(G,u,v))
        yield H,min(values)


if __name__=='__main__':
    tested=0
    for a in range(1,11):
        for b in range(a//2+1):
            for c in range(a,3*a+1):
                G=a,b,c
                for H,t in exhaustive(G,121*a):
                    assert t==gap(G,H)[0],(G,H,t)
                    tested+=1
    print('verified mass shells',tested)
    print('exception to shortest direction heuristic',gap((400,0,441),2041))
