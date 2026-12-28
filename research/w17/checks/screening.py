"""Smooth extension tests for the joint meridian."""
from fractions import Fraction as Q
import sympy as s


def interpolation():
    # q is the cap area fraction. Integrate both components for a polynomial
    # test step on q in [r,2r] with varying angular scale.
    z,x,t=s.symbols("z x t",real=True)
    h=10*x**3-15*x**4+6*x**5
    assert [h.subs(x,k) for k in (0,1)]==[0,1]
    assert all(h.diff(x,i).subs(x,k)==0 for k in (0,1) for i in (1,2))
    t1,t2=s.symbols("t1 t2",positive=True)
    inner=h.subs(x,z/t1-1)
    outer=h.subs(x,z/t2-1)
    p=outer+t*(inner-outer)
    assert s.diff(p,z,t)==s.diff(p,t,z)
    assert s.expand(s.diff(p,t))!=0
    assert s.integrate(s.diff(inner,z),(z,t1,2*t1))==1
    assert s.integrate(s.diff(outer,z),(z,t2,2*t2))==1
    assert s.simplify(t1*s.integrate(s.diff(inner,z)**2,(z,t1,2*t1)))==s.Rational(10,7)
    # Charge m and the joint phase modulo one.
    m=s.Matrix([1,2,2,1])
    D=s.Matrix(4,4,lambda i,j:2*(i==j)-(abs(i-j)==1))
    assert (m.T*D*m)[0]==4 and (-2*(m.T*D*m)[0]/5)%1==s.Rational(2,5)
    print("Both radial periods, the mixed component and the two-sheet character checked.")


def weights():
    # No upper control of u. Test on exact rational data with extreme
    # conformal weights, including equality in the first Cauchy bound.
    for h in (1,10**3,10**12):
        u=[Q(7),Q(6),Q(5*h),Q(12)]
        v=[Q(7),Q(6),Q(5),Q(10)]
        w=[Q(1,7),Q(2,7),Q(1,7),Q(3,7)]
        inv=[a**3/b for a,b in zip(u,v)]
        area=sum(a**4*c for a,c in zip(u,w))
        cap=sum(a*c for a,c in zip(inv,w))
        assert cap*25<=area
        for f in ([1,-1,3,7],inv):
            flux=sum(a*c for a,c in zip(f,w))
            mass=sum(a*a*c/b for a,b,c in zip(f,inv,w))
            assert flux**2<=mass*cap
            assert (flux**2==mass*cap)==(f==inv)
    print("The area bound and exact equality in weighted Cauchy-Schwarz agree.")


def powers():
    a,L,d,c=Q(2,3),Q(5,6),Q(21,20),Q(-5,4)
    b=-c/2-L
    assert d+L-a==Q(73,60)
    assert b==Q(-5,24)
    assert -4*b-2*a==Q(-1,2)
    assert -2*b-2*L==c
    assert -a-L<c
    print("The annular return reaches the screening scale within the mass budget.")


if __name__=="__main__":
    interpolation()
    weights()
    powers()
