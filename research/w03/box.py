"""Rectangular KK charge boxes. The formula below gives a lower bound with
an exact sharpness test. Run with numpy and scipy for direct facet comparisons.
"""
from math import sqrt, gcd
from itertools import product, combinations_with_replacement


def squared_prefix(a,L):
    assert L>=1 and len(a)>=2 and min(a)>0
    w=sorted(a)
    S=[(L*w[0])**2]
    for x in w[1:]:
        S.append(S[-1]+x*x)
    return S


def sharp(a,L):
    # sqrt(Slast) <= 2 sqrt(S0) + sqrt(S1)
    s=squared_prefix(a,L)
    t=s[-1]-4*s[0]-s[1]
    return L==1 or t<=0 or t*t<=16*s[0]*s[1]


def radius_bound(a,L):
    s=squared_prefix(a,L)
    return 1/sqrt(1+sum((v-u)/(sqrt(v)+sqrt(u))**2 for u,v in zip(s,s[1:])))


def direct(a,L):
    import numpy as np
    from scipy.spatial import ConvexHull
    x=np.array([q for q in product(range(-L,L+1),repeat=len(a)) if gcd(*q)==1],
               dtype=float)*np.array(a)
    x/=np.linalg.norm(x,axis=1)[:,None]
    P=ConvexHull(x)
    return float(-P.equations[:,-1].max())


if __name__=='__main__':
    total=success=0
    for d,Lmax in ((2,5),(3,4),(4,2)):
        for a in combinations_with_replacement([1,2,3,10],d):
            for L in range(1,Lmax+1):
                test=sharp(a,L)
                x,y=radius_bound(a,L),direct(a,L)
                assert y>=x-2e-10,(a,L,x,y)
                if test:
                    assert abs(x-y)<2e-10,(a,L,x,y)
                else:
                    assert y>x+1e-10,(a,L,x,y)
                total+=1
                success+=int(test)
    print(total,'facet comparisons;',success,'sharp,',total-success,'strict')
    for a,L in [((1,1,1),3),((1,1,10),2),((1,1,10),4)]:
        print(a,L,sharp(a,L),radius_bound(a,L),direct(a,L))
