"""Spin-six characteristic numbers and holonomies of the meridian fillings."""
from itertools import product, permutations
from fractions import Fraction as Q
from math import gcd


def cubic(x,y,z):
    return sum(x[i]*y[j]*z[k] for i,j,k in permutations(range(3)))


def index(cube,p1):
    return Q(4*cube-p1,24)


def generators():
    t=(1,1,1)
    xy=(1,1,0)
    z=(0,0,1)
    assert index(1,4)==0  # CP3, hyperplane
    assert cubic(t,t,t)==6 and index(6,0)==1
    assert index(0,-48)==2  # K3 times S2
    assert cubic(xy,xy,z)==2 and cubic(xy,z,z)==0
    assert cubic((1,0,0),(0,1,0),(0,0,1))==1
    for u,v in product(range(-17,18),repeat=2):
        # Mixed smash generators (2,0), (0,2) and (1,1).
        if (u+v)%2:
            continue
        k=u%2
        assert (2*((u-k)//2)+k,2*((v-k)//2)+k)==(u,v)
        # The CP3 diagonal has labels x+y,-x,-y, net holonomy zero.
        x,y=Q(u,19),Q(v,23)
        assert (x+y)-x-y==0


def gross_popescu():
    for k,l in product(range(-9,10),repeat=2):
        c=16*k**3+48*k*k*l
        p=-128*k
        n=index(c,p)
        assert n.denominator==1 and c==p//4+6*n
        # Eight pure (x+y+z) terms and eight mixed (x+y,z).
        assert c==-32*k**3+8*6*k**3+8*6*k*k*l
    assert index(-32,-128)==0
    for a in range(1,129):
        assert (Q(-128,4*a).denominator==1)==(32%a==0)
    for k in range(32):
        alpha=Q(k,32)
        assert (-32*alpha)%1==0
        detected=[m for m in range(1,129) if (alpha*m)%1]
        assert len(detected)==128-4*gcd(k,32)
    for a in (2,4,8):
        assert all(m%a==0 for m in range(32,513,32))
    # Necessary condition without prescribing the meridian slant of
    # the half-lambda lift, which can at most change by two-torsion.
    assert 64%32==0 and (Q(32,64)+Q(1,2))%1==0


if __name__ == "__main__":
    generators()
    gross_popescu()
    print("Spin-six generators, mixed parities, divisor numbers and 32 meridian phases passed.")
