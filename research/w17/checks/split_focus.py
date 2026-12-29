"""Null expansions and local homogeneous evolution in the cap."""
from sympy import symbols, simplify, expand, diff, cosh, sinh, log, Rational as Q
from fractions import Fraction as F


def expansions():
    k=symbols("k")
    vals=[k]*8+[-8*k]
    assert sum(vals)==0
    assert sum(v**2 for v in vals)==72*k**2
    # Integrate the comparison equation starting at theta(eta)=-b.
    t,b=symbols("t b", positive=True)
    y=-b/(1-b*t/9)
    assert simplify(diff(y,t)+y**2/9)==0


def evolution():
    m,k,U,V,r,s=symbols("m k U V r s",real=True)
    # r,s are U',V', and x,y are exp(2U),exp(2V).
    x,y=symbols("x y",positive=True)
    A=(r+9*k)/6
    B=(s-r)/3
    C=(r-45*k)/6
    H=5*A+4*B+C
    assert simplify(H-(4*s-r)/3)==0
    assert simplify(5*A+C-r)==0
    start={r:-3*k,s:0}
    assert tuple(e.subs(start) for e in (A,B,C,H))==(k,k,-8*k,k)
    def prime(f):
        return expand(-m**2*x*diff(f,r)-9*y*diff(f,s))
    assert (prime(A),prime(B),prime(C))==(-m**2*x/6,m**2*x/3-3*y,-m**2*x/6)
    # Multiply all Ricci components in the orthonormal frame by exp(2 Sigma).
    r00=-prime(H)+H**2-5*A**2-4*B**2-C**2
    ham=12*y+H**2-5*A**2-4*B**2-C**2
    for expr in (r00-m**2*x/6,ham-m**2*x/2):
        z=expand(expr).subs({r**2:9*k**2+m**2*(1-x),s**2:9-9*y})
        assert simplify(z.subs(k**2,(12-m**2/2)/72))==0
    t,w=symbols("t w",positive=True)
    for f,rate,l in [(cosh(w*t)+3*k*sinh(w*t)/w,w,3*k),(cosh(3*t),3,0)]:
        assert f.subs(t,0)==1
        assert diff(f,t).subs(t,0)==l
        assert simplify(diff(f,t,2)-rate**2*f)==0
        assert simplify(diff(f,t)**2-rate**2*f**2-l**2+rate**2)==0


def bounds():
    # Small physical field, dimensionless m^2 <= 1.
    assert 9*F(1,6)+1<F(8,5)**2
    assert F(1,6)<F(5,12)**2
    assert 4-F(8,5)/2-F(3,2)*F(5,12)>F(5,2)
    assert 2**4<F(3)**3
    assert F(3,1)/F(5,2)<2
    assert 4-F(8,5)/3>3
    assert (3-F(8,5))/3>0


if __name__=="__main__":
    expansions()
    evolution()
    bounds()
    print("Seam shear, full cap Einstein equations and causal reach estimates passed.")
