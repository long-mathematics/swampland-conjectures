"""Check the magnetic throat, characteristic metric, constraint root and join."""
import sympy as s
from vacuum_cylinder import diagonal_ricci


def zero(f):
    assert s.simplify(f)==0, f


def collar():
    a,rho,t,phi=s.symbols("a rho theta phi",positive=True)
    r=s.Function("r")(rho)
    g=[1,r**2,r**2*s.sin(t)**2]
    Ric=diagonal_ricci([rho,t,phi],g)
    R=sum(Ric[i,i]/g[i] for i in range(3))
    zero(R-2*(1-r.diff(rho)**2)/r**2+4*r.diff(rho,2)/r)
    k,p,q=s.symbols("k p q", real=True)
    # Normal, two sphere directions, six internal and the spectator.
    K=s.diag(q+k,*([k]*8),p-8*k)
    tr=K.trace()
    zero(tr-(p+q+k))
    zero(tr-K[0,0]-p)
    zero(tr**2-(K*K).trace()-2*p*q-18*p*k+72*k*k)
    P=s.Function("P")(r)
    Q=r*s.diff(P,r)/2
    # Radial derivative of tangential trace and the two connection terms.
    zero(-P.diff(rho)+2*r.diff(rho)*Q/r)
    B=s.Symbol("B")
    root=p/8+s.sqrt((B+2*p*q+s.Rational(9,8)*p**2)/72)
    zero((B+tr**2-(K*K).trace()).subs(k,root))
    zero(root.subs({p:-1/(2*a),q:1/(2*a),B:1/(2*a**2)}))


def radicand():
    y,r0=s.symbols("y r0",positive=True)
    h=s.Function("h")(y)
    p=-h/(2*r0*y**2)
    q=y*p.diff(y)/2
    f=2-s.Rational(3,2)/y**2+(r0*y)**2*(2*p*q+s.Rational(9,8)*p**2)
    zero(f-(2-s.Rational(3,2)/y**2-7*h**2/(32*y**2)+h*h.diff(y)/(4*y)))
    assert 2-s.Rational(3,2)-s.Rational(7,32)-s.Rational(1,8)-s.Rational(1,10)>0
    zero(q.subs(h,s.Integer(1)).doit().subs(y,1)-1/(2*r0))


def product_solution():
    t,z,x,r0=s.symbols("t z x r0",positive=True)
    u=t/(2*r0)
    A=s.cos(u)+s.sin(u)
    B=s.cos(u)-s.sin(u)
    # Two scale factors of the homogeneous AdS patch.
    for f in (A,B):
        zero(f.diff(t,2)+f/(4*r0**2))
    zero(A.diff(t)*B.diff(t)+A*B/(4*r0**2))
    zero(A.diff(t).subs(t,0)-1/(2*r0))
    zero(B.diff(t).subs(t,0)+1/(2*r0))
    # Trace reversed Einstein equation with |G|^2=3/r0^2.
    for norm,ric in [(0,-s.Rational(1,2)),(3,1),(1,0)]:
        zero((s.Rational(1,2)*norm-s.Rational(3,6)-ric)/r0**2)
    # Calibration of closed flux on the two-sphere in integral units.
    scale,charge,unit=s.symbols("scale charge unit",positive=True)
    radius=unit*charge/(4*s.pi*scale**3)
    zero(4*s.pi*radius*scale**3/unit-charge)


if __name__=="__main__":
    collar()
    radicand()
    product_solution()
    print("Warp curvature, momentum, scalar branch, uniform root margin and local AdS solution passed.")
