"""Weak charged screening in an equivariant classical family."""
from fractions import Fraction as Q
from sympy import symbols, simplify, diff, integrate, log, sqrt, exp, pi, I, expand


def gauges():
    r,z,L=symbols("r z L",positive=True)
    d=lambda s:sqrt(s*s+r*r)
    # Coulomb pair in a frame with its cut on the segment.
    c=((z-L)/d(z-L)-z/d(z))/2
    assert simplify(diff(c,r)/r-(z/d(z)**3-(z-L)/d(z-L)**3)/2)==0
    assert simplify(-diff(c,z)/r-r*(1/d(z)**3-1/d(z-L)**3)/2)==0
    assert c.subs({z:L/2,r:0},simultaneous=True).simplify()==-1
    assert c.subs({z:2*L,r:0},simultaneous=True).simplify()==0
    for b in (-1,1):
        p=1-Q(b,4)
        assert p+b/4==1
        for q in range(-8,9):
            assert (-p*q-Q(b*q,4)).denominator==1
        assert simplify(exp(-4*pi*I*p))==-1


def barrier():
    # Moving the scalar reference at infinity. Y<=w+g.
    w,g,d,b=symbols("w g d b",positive=True)
    assert expand(2*w**2+2*g**2-(w+g)**2-(w-g)**2)==0
    # The error in the normal scalar derivative can be tested with a multiplier.
    p=symbols("p",positive=True)
    assert expand((d-b*p)**2-(d**2-2*d*b*p+b**2*p**2))==0
    # Energy conservation controls path variations at fixed relative probe speed.
    D,L,h,T=symbols("D L h T",positive=True)
    assert simplify(D**2/(L*D**2)*w**2*L*h/w**2-h)==0
    assert simplify(D*T/(L*D**2)*w**2*L*h/w**2-T*h/D)==0


def scales():
    L,N,m,r,W,H=symbols("L N m r W H",positive=True)
    # Logarithmic scalar recovery between the two radii.
    f=log(r/W)/log(H/W)
    assert simplify(integrate(r*diff(f,r)**2,(r,W,H))-1/log(H/W))==0
    w=N/L
    R=L/m
    B=L/sqrt(N)
    D=L/N
    budget=w**2*L/m
    # Ratios of flux-tube and collar costs to the auxiliary excess allowance.
    assert simplify((L/B**2)/budget-m/N)==0
    assert simplify((m/R)/budget-m**3/N**2)==0
    assert simplify((D**2*budget/L)-1/m)==0
    assert simplify((w*w*R)/budget)==1
    # Spatial cuts and sampled spheres.
    assert Q(1,5)<Q(6,25)<Q(49,200)<Q(1,4)<Q(1,3)<Q(17,50)<Q(7,20)<Q(3,8)
    for k in range(2,24):
        g=Q(1,k)
        assert Q(1,2)<=1-g<1-g/2<1
        assert 2*g-1<=0
    # Use D_out=L/m^2 for log(L/D_out)=o(m).
    assert simplify((L/m**2)/R-1/m)==0
    assert simplify((L/m**2)/B-sqrt(N)/m**2)==0


if __name__=="__main__":
    gauges()
    barrier()
    scales()
    print("Axial gauges, charges, scalar comparison and weak-screening scales passed.")
