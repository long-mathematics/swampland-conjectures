"""Exponents and circuit choices for stationary charged screening."""
from fractions import Fraction as Q
from math import comb, ceil
from sympy import symbols, diff, integrate, simplify, log


def local():
    # Rescaled L^{3/2} curvature is controlled by local L^2 times r^{1/2}.
    assert 3*(Q(2,3)-Q(1,2))==Q(1,2)
    # H1 -> L6, and gradient of gauge comparisons from dg = gA-Bg.
    assert Q(2,6)<Q(1,2)
    assert Q(1,6)+Q(1,2)==Q(2,3)
    assert Q(2,3)-Q(1,3)==Q(1,3)
    # H1 -> W2,3/2 -> W1,3; then L^{12}*L^3 -> L^{12/5}.
    assert Q(1,12)+Q(1,3)==Q(5,12)
    assert Q(5,12)-Q(1,3)==Q(1,12)
    r,d,L=symbols("r d L",positive=True)
    assert simplify(integrate(1/r,(r,d,L))-log(L/d))==0


def margins():
    g0,g1=Q(49,200),Q(17,50)
    a,b=Q(247,1000),Q(337,1000)
    c=Q(1,1000)
    assert g0<a<Q(1,4)-2*c<Q(1,3)+2*c<b<g1
    assert c+Q(1,100)<Q(1,32)


def scales():
    for n in range(9,50):
        # ell = log L, N=L^(1/n), k based on outer D=L^(1-1/n^2).
        g=Q(1,n)
        inner,outer=1-2*g,1-g*g
        assert 0<inner<1-g<1-g/2<outer<1
        assert 2*g-1<0
        assert 2*inner+2*g-2==-2*g
        assert (1-outer)/g==g
        assert 1-inner==2*g
        for beta in (0,1,8,17):
            k=ceil((beta+2)*n*n)
            count=k+1+(-k)%4
            assert count>k and count%4==1
            for alpha in (inner,outer):
                assert 2*(k+1)*(1-alpha)>beta+1
    for k in range(1,36):
        c=[(-1)**i*comb(k+1,i+1) for i in range(k+1)]
        assert sum(c)==1 and sum(map(abs,c))==2**(k+1)-1
        for j in range(1,k+1):
            assert sum(w*x**j for x,w in enumerate(c,1))==0


if __name__=="__main__":
    local()
    margins()
    scales()
    print("Gauge compactness exponents, margins and two synchronized scales passed.")
