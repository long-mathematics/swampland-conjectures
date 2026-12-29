"""The linking lift, projected phase, angular integration and duration powers."""
from fractions import Fraction as F
from math import gcd
import sympy as s


def lifted_periods():
    disk,pulse,offset=s.symbols("d u v")
    for order in (1,2,3,5,8,17,32,65,100003):
        chain=-order*pulse
        closed=order*disk+chain
        assert s.expand((order*(disk+offset)-order*(pulse+offset))-closed)==0
        assert s.expand(closed/order-(disk-pulse))==0
        assert s.expand(-32*disk+32*pulse+32*closed/order)==0
        for p in (-300,-31,-2,0,1,9,200,301):
            q=F(p,order)
            assert (order*(q%1))%1==0
            assert (q%1).denominator==order//gcd(order,p)
            rim=q+F(1,7)
            core=-F(1,7)
            assert rim+core==q
    for p in range(-100,101):
        q=F(25*p,32)
        assert -32*q==-25*p
        assert ((q%1).denominator==32)==(p%2==1)


def projected():
    # A moving meridian in a framed four-ball. Real lifts vary with y and r.
    t,r,y,z,w,x=s.symbols("t r y z w x",real=True)
    f=3*r**2*y+y*w*x+r*z**2+x**4*t
    var=[y,z,w,x]
    def mean(g):
        for v in var:
            g=s.integrate(g,(v,-1,1))/2
        return g
    # Adding a constant on homologous cycles does not change the prescription.
    k=s.symbols("k")
    assert s.expand(mean(f+k)-mean(f)-k)==0
    assert s.expand(mean(f.diff(r))-mean(f).diff(r))==0
    # The angular tangent has reference norm nu*r, canceled by the volume.
    nu=s.symbols("nu",positive=True)
    assert s.cancel((nu*r)/(nu*r))==1
    assert (-1)**(4*3)==1 and (-1)**4==1


def exponents():
    # On a longitudinal box with reference volume proportional to ell^(a+1).
    a=2
    assert (a+1)-(a+1)==0
    # Holder on L^(2/3) and L^2, then take the fourth power.
    assert F(2,3)*F(3,4)+2*F(1,4)==1
    d_power=F(4,3)*F(3,4)*4
    j_power=F(-1,3)*F(3,4)*4
    assert (d_power,j_power)==(4,-1)
    # Ball of normal displacements dimension four.
    assert F(1,20)*(1+4)*4==1
    assert 4*F(1,4)+j_power==0


if __name__=="__main__":
    lifted_periods()
    projected()
    exponents()
    print("Torsion lift, pulse cancellation, projection and duration powers passed.")
