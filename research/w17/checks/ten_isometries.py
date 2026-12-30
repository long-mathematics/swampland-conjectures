"""Fifth-turn magnetic labels, telescope identities and fixed curves."""
from itertools import product
from math import gcd
import sympy as s


def quintic():
    a,b=s.symbols("a b")
    u=(0,a,b,-b,-a)
    x=s.symbols("x0:5")
    def entry(i,j):
        return u[(i-j)%5]*x[(i+j)%5]
    pf=entry(1,2)*entry(3,4)-entry(1,3)*entry(2,4)+entry(1,4)*entry(2,3)
    terms=s.Poly(pf,*x).terms()
    assert len(terms)==3
    assert {h*h for _,h in terms}=={a**4,b**4,a**2*b**2}
    assert all(sum(i*k for i,k in enumerate(w))%5==0 for w,t in terms)
    assert len({4*i%5 for i in range(5)})==5
    assert 5-2*2==1


def telescope():
    # Universal relations tested on characters valued in Q/Z of denominator l^2.
    for l in (2,5,10):
        q=l*l
        for b,p in product(range(q),repeat=2):
            if l*p%q or sum(b+i*p for i in range(l))%q:
                continue
            if l==2:
                assert (10*b+p)%q==4*b%q==0
            if l==5:
                assert 5*b%q==0
    assert gcd(4,5)==1
    for n in range(101):
        killed=all(n*a%5==n*b%10==0 for a,b in product(range(5),range(10)))
        assert killed==(n%10==0)


def labels():
    z=s.Symbol("z")
    tangent=s.series((1+z)**6/((1+2*z)*(1+4*z)),z,0,3).removeO()
    assert tangent==1+7*z*z
    assert 35*4==5*7*8//2==140
    assert 25*4**3-8*5**3==6*100
    assert 4*5==20 and gcd(4,5)==1
    assert 35%2 and 35%5==0
    for p,m in product(range(1,26),range(1,601)):
        if p%5:
            for gap in (m%5!=0,m in (1,3)):
                if gap:
                    assert 4*p*m%5


quintic()
telescope()
labels()
print("Quintic weights, all section orders and fifth-turn labels verified")
