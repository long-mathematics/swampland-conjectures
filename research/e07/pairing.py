"""Exact lattice tests for fixed rank-two fans."""
from fractions import Fraction
from functools import cache
from links import factor, product, root, show
from lower import all_polygons


def test(d,w):
    m=d-2
    kk, string=True,True
    for i,x in enumerate(w):
        z={(0,1):1}
        interior=1
        for j in range(i+1,len(w)):
            y=w[j]
            z=product(z,factor(d,w[j-1],y))
            rad,c=root((x or 1)*(y or 1))
            rational=all(bit or k==rad for bit,k in z)
            q=Fraction(1,m)-Fraction(z.get((0,rad),0),m*interior*c)
            if x*y:
                kk &= rational and (q*x).denominator==1 and (q*y).denominator==1
            else:
                string &= rational and (q*(2 if x+y else 4)).denominator==1
            if y:
                interior*=m+y
    return kk,string


@cache
def lattice(d):
    return {w for w in all_polygons(d) if all(test(d,w))}


if __name__ == '__main__':
    for d in range(9,2,-1):
        W=all_polygons(d)
        K={w for w in W if test(d,w)[0]}
        L=lattice(d)
        print(d,len(W),len(K),len(L),*map(show,sorted(L)))
