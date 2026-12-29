"""Magnetic truncation, scalar contraction, and the constrained propagation scales."""
from sympy import Matrix, symbols, simplify, expand, diff, eye, Rational
from itertools import product
from fractions import Fraction as Q


def current():
    x=Matrix(symbols("x:3",real=True))
    y=Matrix(symbols("y:3",real=True))
    # Curl of Im(conj(z)Dz), apart from density times field, is 2*x cross y.
    j=2*x.cross(y)
    e=x.dot(x)+y.dot(y)
    assert expand(e*e-j.dot(j)-(x.dot(x)-y.dot(y))**2-4*x.dot(y)**2)==0
    # Orthogonal and longitudinal parts of the radial truncation derivative.
    m,w,h,t,z,M,N=symbols("m w h t z M N",real=True)
    dB=Matrix([M,0,m*N])
    dT=Matrix([h,0,w*N])
    assert expand(dB.dot(dT)-dT.dot(dT)-((M-h)*h+w*(m-w)*N*N))==0
    # h = d|B| + alpha/2*dq - dK on the active region.
    alpha=symbols("alpha",positive=True)
    assert expand(dB.dot(dT).subs(M,h-alpha*t/2+z)-dT.dot(dT)-
                  (m-w)*w*N**2+alpha*t*h/2-z*h)==0
    assert simplify((alpha/2)*2-alpha)==0


def huber():
    K=Q(7,3)
    def F(x):
        return (x*x-max(Q(0),abs(x)-K)**2)/2
    for i,j in product(range(-65,66),repeat=2):
        a,b=Q(i,4),Q(j,7)
        assert F(a)<=F(b)+K*abs(a-b)
        y=max(-K,min(K,a))
        assert F(a)==y*a-y*y/2
        if abs(b)<=K:
            assert F(a)>=a*b-b*b/2
    # Nonnegative sharp coefficient after moving the discount to the left.
    m,w,q,alpha,r,d,N=symbols("m w q alpha r d N")
    lhs=d+m*w*N+alpha*m*w*q
    rhs=r*(d+w*w*N+alpha*w*w*q)
    assert expand(lhs-rhs-((1-r)*d+w*(m-r*w)*(N+alpha*q)))==0


def scalar():
    d,t,h,x,z=symbols("d t h x z",positive=True)
    # h=|Y|/delta, 0<=h<=1.  Taper Z by 1-h^2/2.
    a=1-h*h/2
    assert expand(1-a*a-h*h*Rational(3,4)-h*h*(1-h*h)/4)==0
    # A scalar directional derivative of the taper has magnitude <= h*t.
    gap=x*x-(a*x+h*t*z)**2
    assert expand(gap-(h*h*x*x/4-3*t*t*z*z)-
                  ((h*x-2*a*t*z)**2/2+(1-h*h)*h*h*x*x/4+
                   (3-h*h-2*a*a)*t*t*z*z))==0
    assert expand(3-h*h-2*a*a-(1+h*h-h**4/2))==0


def propagation():
    # x=sqrt(eigenvalue). Bounds for the integrated displacement multiplier.
    for i,j in product(range(81),range(1,101)):
        t=Q(i,3)
        x=Q(j,13)
        assert min(t*t*x/2,2/x)**2*(1+x*x)<=4*(1+t)**2
        assert min(t,1/x)**2*(1+x*x)<=2*(1+t)**2
        # Bootstrap Z <= C (1+t)(eps + t Z^2) with C=2 and trial Z=4*(1+t)*eps.
        eps=Q(1,64)/(1+t)**3
        z=4*(1+t)*eps
        assert 2*(1+t)*(eps+t*z*z)<z


if __name__=="__main__":
    current()
    huber()
    scalar()
    propagation()
    print("Curl coefficient, magnetic truncation, scalar taper, propagator and bootstrap passed.")
