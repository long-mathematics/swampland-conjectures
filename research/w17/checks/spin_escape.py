"""Two-scalar Einstein reduction, radial estimates and the four-flight test."""
import sympy as sp


def zero(value):
    assert sp.simplify(value)==0, value


def reduction():
    # Internal metric radii exp(b),exp(c) in dimensions 6 and 1.
    a,b,k=sp.symbols("a b k", real=True)
    G=sp.diag(6,1)+sp.Matrix([6,1])*sp.Matrix([[6,1]])/2
    assert G.is_positive_definite
    w=sp.Matrix([a,b])
    zero((w.T*G*w)[0]-6*a**2-b**2-(6*a+b)**2/2)
    zero(k+(6*k-8*k)/2)
    zero((w.T*G*w)[0].subs({a:k,b:-8*k})-72*k**2)
    # Einstein spatial Ricci scalar against both scalar data.
    p,d,g=sp.symbols("p d g", positive=True)
    v=p**sp.Rational(4,7)
    R4sp=-8*v**(-5)*(v.diff(p)*d+v.diff(p,2)*g)
    R9=-sp.Rational(32,7)*p**(-sp.Rational(11,7))*d
    Ekin=R9*p**(-sp.Rational(12,7))
    Egrad=G[0,0]*(sp.log(p**sp.Rational(2,7)).diff(p))**2*g*p**(-sp.Rational(16,7))
    zero(R4sp-Ekin-Egrad)
    r=sp.symbols("r", positive=True)
    P=sp.Function("P")(r)
    R=r*P**sp.Rational(8,7)
    zero(R.diff(r)/P**sp.Rational(8,7)-1-8*r*P.diff(r)/(7*P))


def escape():
    u,v,b,a,r=sp.symbols("u v b a r", positive=True)
    # Flat causal diamond bound for light reaching a large radial receiver.
    # Reception at radius r and time r-b, emission at (T,q).
    y,x,T=sp.symbols("y x T",real=True)
    gap=(r-b-T)**2-(r-y)**2-x**2
    zero(gap-2*r*(y-b-T)-(b+T)**2+x**2+y**2)
    # At u<-a the angular cost of catching a radial light ray is
    # bounded by the loss of acos(F).  Put u=-a-b for the sign checks.
    t=sp.symbols("t", real=True)
    F=(v+t+2*a)/(v-t)
    zero(F.diff(t)*F.diff(v)/(1-F**2)-1/(v-t)**2)
    for partial in (F.diff(t),F.diff(v)):
        assert sp.factor(partial.subs(t,-a-b)).is_positive
    zero(F.subs(t,-v)-a/v)
    zero(F.subs(t,-a)-1)
    zero(sp.integrate(9/v**2,(v,a,sp.oo))-9/a)
    # The radial speed bound lambda >=1/3 is preserved for eps<=.01.
    eps=sp.Rational(1,100)
    assert sp.exp(-4*eps/(1-6*eps))/2 > sp.Rational(1,3)
    assert 1-6*eps>0


def flights():
    R,t=sp.symbols("R t",positive=True)
    s=sp.Rational(4,5)*R
    x=R*(s-t)/(2*s)
    y=R*(t+s)/(2*s)
    zero(x.diff(t)**2+y.diff(t)**2-sp.Rational(25,32))
    zero(x**2+y**2-t**2-R**2/2+sp.Rational(7,32)*t**2)
    zero((x**2+y**2-t**2).subs(t,s)-sp.Rational(9,25)*R**2)
    zero(4*s**2-2*R**2-sp.Rational(14,25)*R**2)
    # Oriented direct minus crossed pairing of opposite sources and drains.
    from math import atan2, pi
    paths=[((1,0),(0,1),1),((-1,0),(0,-1),1),
           ((1,0),(0,-1),-1),((-1,0),(0,1),-1)]
    angular=sum(sign*atan2(i*l-j*k,i*k+j*l) for (i,j),(k,l),sign in paths)
    assert abs(angular-2*pi)<1.e-14
    assert sp.Rational(9,25)*R/2 > R/100


if __name__=="__main__":
    reduction()
    escape()
    flights()
    print("Einstein frame, radial comparison, causal margins and four-flight winding passed.")
