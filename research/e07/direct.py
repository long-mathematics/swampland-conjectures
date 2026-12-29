"""Second exact lattice-polygon search in rational coordinates."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product
from functools import cache
from links import canon


def sqrt_q(z):
    t=Q(isqrt(z.numerator),isqrt(z.denominator))
    return t if t*t==z else None


def arrow(x,y):
    # All required multiples on an unordered pair.
    if x and y:
        return x,y
    return (2,) if x+y else (4,)


def direct(d):
    c=Q(1,d-2)
    labels=range(11-d)
    length={x:c+(Q(1,x) if x else 0) for x in labels}

    def edge(x,y):
        return (x+y>0 and d+x+y+int(x*y==0)<=11)

    @cache
    def choices(x,y):
        forw=[]
        for z in labels:
            if not edge(y,z):
                continue
            ratio=(length[z]*length[y]-c*c)/(length[x]*length[y]-c*c)
            t=sqrt_q(ratio)
            if t is not None:
                forw.append((z,-t,(1+t)*c/length[y]))
        return forw

    def compatible(x,y,q):
        return all((n*q).denominator==1 for n in arrow(x,y))

    def rec(w,p):
        a,b=length[w[0]],length[w[1]]
        for z,alpha,beta in choices(w[-2],w[-1]):
            u,v=[alpha*x+beta*y for x,y in zip(p[-2],p[-1])]
            if v==0 and u>0:
                if z==w[0] and u==1:
                    yield canon(w)
                continue
            if p[-1][1]<=0 and v>0:
                continue  # strictly crossed the initial ray
            if not all(compatible(t,z,c-(a*u+c*v)*g-(c*u+b*v)*h)
                       for t,(g,h) in zip(w,p)):
                continue
            yield from rec(w+(z,),p+((u,v),))

    return {w for x,y in product(labels,repeat=2) if edge(x,y)
            for w in rec((x,y),((1,0),(0,1)))}


def segments(d):
    c=Q(1,d-2)
    for x in range(12-d):
        for y in range(x,12-d):
            h=sqrt_q((c+(Q(1,x) if x else 0))*(c+(Q(1,y) if y else 0)))
            if h is not None and all((n*(c+h)).denominator == 1 for n in arrow(x,y)):
                yield x,y


if __name__ == '__main__':
    from pairing import lattice
    for d in range(9,2,-1):
        W=direct(d)
        assert W==lattice(d)
        print(d,len(W),'polygons',len(set(segments(d))),'segments')
