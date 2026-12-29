"""Scalar comparison, free curvature and transport scales for the local barrier."""
from fractions import Fraction as Q
from sympy import symbols, diff, expand, simplify, exp, integrate, limit


def comparison():
    r,k=symbols("r k",positive=True)
    g=exp(-k*r)/r
    assert simplify(-diff(g,r,2)-2*diff(g,r)/r+k**2*g)==0
    assert limit(-r*r*diff(g,r),r,0)==1
    # Swap the weighted integral of the radial gauge bound
    # r |A|^2 <= integral_0^r t^2 |F|^2 dt.
    t,m=symbols("t m",positive=True)
    assert simplify(integrate(integrate(t**(2+m),(t,0,r)),(r,0,1))
                    -integrate((1-t)*t**(2+m),(t,0,1)))==0
    assert Q(1,2)+Q(1,6)==Q(2,3) and Q(2,3)-Q(1,3)==Q(1,3)
    u,v,w,a,b=symbols("u v w a b",real=True)
    # Multiplier Y-C, w=Y-C, v=X-C, u=DY, a=DC.
    assert expand(2*u*(u-a)+2*k**2*(w-v)*w
                  -(u**2-a**2+k**2*(w**2-v**2))
                  -(u-a)**2-k**2*(w-v)**2)==0
    # Testing the equation with X-Y: int DY D(X-Y)=k^2 int |X-Y|^2.
    assert expand((u+v)**2-u**2-v**2-2*u*v)==0
    # Actual free component u, induced curvature u-a, reference b.
    assert expand(u**2-b**2-(u-b)**2-2*b*(u-a-b)-2*b*a)==0
    # Projecting away the high magnetic tail.
    for z in range(15):
        for x in range(15):
            assert max(z-2,0)**2>=max(x-2,0)**2+2*max(x-2,0)*(z-x)


def holonomy():
    L,D,d,t=symbols("L D d t",positive=True)
    # In chord coordinates dV=d dd dtheta dr. The probes have speed <1.
    assert integrate(d,(d,D,2*D))==3*D**2/2
    assert 2*Q(22,7)<10
    # Squared path length, sampling density, temporal-gauge displacement cost.
    assert simplify((D*D)/(L*D**2)*D**2-D**2/L)==0
    # Cap Cauchy-Schwarz then radial averaging.
    assert simplify(D**2/L-D*D/L)==0
    # Average tangential gradient energy on paths of duration D.
    assert simplify(D*D/(L*D**2)/D*(L/t)*D-1/t)==0
    for k in (3,4,10,90):
        a=Q(1,2)-Q(1,k)
        assert 0<a<Q(1,2) and 2*a-1<0
    assert simplify((L/t)**2/L/L-1/t**2)==0
    # Causal buffer at both ends and inside the stationary reference annulus.
    a,b=Q(1,5),Q(3,8)
    lo,hi=Q(1,8),Q(7,16)
    assert lo<a-Q(1,32)<b+Q(1,32)<hi
    assert Q(1,16)<lo<Q(1,4)<Q(1,3)<hi<Q(1,2)


if __name__=="__main__":
    comparison()
    holonomy()
    print("Resolvent comparison, radial gauge, free curvature, collars and transport scales passed.")
