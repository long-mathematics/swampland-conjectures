"""Meridian geometry, end flattening and one-spectator initial constraints."""
import sympy as sp


def exterior():
    q, a = sp.symbols("q a", positive=True)
    # q = tan(theta), d/dtheta = (1+q^2)d/dq.
    F = a*q/sp.sqrt((1+q**2)*(1+a**2*q**2))
    def angle(f):
        return (1+q**2)*sp.diff(f,q)
    lam = (1+a**2*q**2)/(1+q**2)
    assert sp.factor(-angle(angle(F))/F-1-3*a**2/lam**2)==0
    assert sp.limit(angle(F),q,0)==a
    assert sp.limit(angle(F),q,sp.oo)==-1
    # Comparison with the round Green function, x=cos(r), r measured
    # from the smooth pole, y=cosh(s).
    x,y=sp.symbols("x y",positive=True)
    U=(2*(y-x))**(-sp.Rational(1,2))
    lap=(y**2-1)*U.diff(y,2)+y*U.diff(y)+(1-x**2)*U.diff(x,2)-2*x*U.diff(x)
    assert sp.simplify(lap/U)==sp.Rational(1,4)
    # Flattening a radial exponential by slowing its log derivative.
    # If (log u)'' <= 3 a^2/8 then the residual curvature is positive.
    assert sp.factor(2*(1+3*a**2)-8*(sp.Rational(1,4)+3*a**2/8)-3*a**2)==0


def seam():
    R,dR,dt,L,dot,w=sp.symbols("R dR dt L dot w",positive=True)
    ds=dt/L
    dtheta=dR/L-R*dot*dt/L**2
    actual=(w*L)**2*(ds**2+dtheta**2)
    changed=w**2*(dt**2+(dR-R*dot*dt/L)**2)
    assert sp.factor(actual-changed)==0
    assert sp.simplify(changed.subs({dot:0,w:1})-dt**2-dR**2)==0
    a,f,term=sp.symbols("a f term",positive=True)
    modified=w**2*(f+L*term-a*R)**2
    assert sp.simplify(modified.subs(f,a*R)-(w*L*term)**2)==0
    # Scalar curvature at infinite axial scale from a warped circle.
    r=sp.symbols("r",positive=True)
    f=sp.Function("f")(r)
    gamma=-f*f.diff(r)
    K=sp.factor((gamma.diff(r)-gamma*f.diff(r)/f)/f**2)
    assert sp.factor(K+f.diff(r,2)/f)==0


def constraints():
    k=sp.symbols("k",real=True)
    K=sp.diag(*([k]*9+[-8*k]))
    tr=K.trace()
    assert tr==k
    assert (K-tr*sp.eye(10))[:9,:]==sp.zeros(9,10)
    assert (K*K).trace()-tr**2==72*k**2
    H,u,e,c=sp.symbols("H u e c",positive=True)
    assert sp.factor((e*H**(-8)*u**(-8))/(c*H**(-2)*u**(-4))
                     -e/(c*H**6*u**4))==0
    b,T,L,s=sp.symbols("b T L s",positive=True)
    cut=sp.log(L*b**2/T)
    assert sp.simplify(sp.integrate(L*b**2*sp.exp(-s),(s,cut,sp.oo))-T)==0
    # The coefficient of 1/r in the inverted conformal factor is M/2.
    D,r=sp.symbols("D r",positive=True)
    assert sp.limit(r*((1+L*D/r)**4-1),r,sp.oo)==4*L*D


if __name__=="__main__":
    exterior()
    seam()
    constraints()
    print("Angular curvature, round comparison, taper, radial seam and one-spectator constraints passed.")
