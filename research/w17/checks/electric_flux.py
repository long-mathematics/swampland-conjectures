"""Born-Infeld force, stretched-string scale and observation window."""
import sympy as s
from fractions import Fraction as F


def brane():
    e,tau,J,L=s.symbols("e tau J L",positive=True)
    g=s.Symbol("gamma",positive=True)
    mat=s.diag(-1,1,1,1)
    mat[0,1]=e
    mat[1,0]=-e
    G=(mat.inv()+mat.inv().T)/2
    root=-mat.det()
    assert (G-s.diag(-1/root,1/root,1,1)).applyfunc(s.cancel)==s.zeros(4)
    assert s.simplify(s.diff(-tau*s.sqrt(root),e)-tau*e/s.sqrt(root))==0
    rho=tau*g
    t=tau/g
    stress=s.diag(rho,-rho,-t,-t)
    assert (-tau*G/g-stress).subs(e**2,1-1/g**2).applyfunc(s.cancel)==s.zeros(4)
    assert s.simplify(s.sqrt(root)*(1/s.sqrt(root))**2-1/s.sqrt(root))==0
    assert s.simplify(s.diff(s.sqrt((tau*L)**2+J**2),L)-
                      tau**2/s.sqrt(tau**2+(J/L)**2))==0
    trace=(stress*s.diag(-1,1,1,1)).trace()
    grav=(stress**2).trace()-trace**2/4
    assert s.expand(grav-(rho-t)**2)==0
    j2=rho**2-tau**2
    assert s.expand(grav+rho**2-2*j2-t**2)==0
    assert s.expand(grav+rho**2+2*j2-(2*rho-t)**2)==0
    print("Open metric, fixed-charge stress and both relative attraction squares checked.")


def surface():
    z,b,r0=s.symbols("z b r0",positive=True)
    r=r0*s.cosh(z/r0)
    assert s.simplify(r*r.diff(z,2)-1-r.diff(z)**2)==0
    edge=r.subs(z,r0*b)
    assert s.simplify((r.diff(z)/s.cosh(z/r0)).subs(z,r0*b)-s.tanh(b))==0
    area=2*s.pi*s.integrate(r*s.cosh(z/r0),(z,-r0*b,r0*b))
    action=area-2*s.pi*s.tanh(b)*edge**2
    assert s.simplify(s.trigsimp(action-s.pi*(2*b*r0)**2/(2*b)))==0
    print("The free boundary and subtracted catenoid action agree.")


def scales():
    # Log powers after the factors of g and gamma cancel via g gamma^3=H^-5/4.
    D=F(21,20)
    a,R,L,T=F(2,3),F(3,4),F(5,6),F(7,8)
    c=F(-5,4)
    assert 0<a<R<L<T<1
    assert 2*D-1==F(11,10)>1
    assert D-1-a==F(-37,60)
    assert c+1==F(-1,4)
    assert c+2*T-2*D==F(-8,5)
    assert T-L-(L-a)/2==F(-1,24)
    assert c+2*L==F(5,12)
    assert c+a+L==F(1,4)
    # Largest angular source width divided by the smallest separation.
    assert L-a-D<0
    print("A single set of scales meets the open-mode, force and tunneling tests.")


if __name__=="__main__":
    brane()
    surface()
    scales()
