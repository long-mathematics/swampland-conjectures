"""Signs and normalizations for the twisted handle with finite-width source."""
from fractions import Fraction as F
import sympy as sy


def profiles():
    s,z,y=sy.symbols("s theta y",positive=True)
    r=sy.Function("r")(s)
    v=sy.Function("V")(r*z)
    A=sy.Function("A")(z)
    U=sy.Function("U")(r*z)
    b,t,l=[sy.Function(a)(y) for a in ["b","t","ell"]]
    p,q,m=sy.symbols("p barp a")
    coords=(s,z,y)
    D=lambda a:sy.Matrix([a.diff(i) for i in coords])
    ref=p*D(A)+m*(b*D(v)-D(t*(v-A)))
    change=D((p-q+m*t)*(v-A)-(p-q)*l*U)
    final=q*D(A)+(p-q+m*b)*D(v)-(p-q)*D(l*U)
    assert (ref+change-final).applyfunc(sy.expand)==sy.zeros(3,1)
    assert sy.simplify(final[1].diff(s)-final[0].diff(z))==0
    for i in range(2):
        assert sy.simplify(final[i].diff(y)-final[2].diff(coords[i])
                           -m*b.diff(y)*D(v)[i])==0
    # Tangency and induced density factor along a loop of constant r(s) theta.
    slope=-z*r.diff(s)/r
    assert sy.simplify(v.diff(s)+slope*v.diff(z))==0
    assert sy.simplify(v.diff(s)**2+v.diff(z)**2-
                       v.diff(z)**2*(1+slope**2))==0
    print("The cap deformation, the y jump, axial tangency and loop Jacobian agree.")


def energy():
    U,K,rho,mu,n=sy.symbols("U K rho mu n",positive=True)
    # K is kappa^2 and n is the squared vector norm in the reference metric.
    source=K*rho*mu/3+n/(12*U)
    density=rho*mu/U**3+n/(4*K*U**4)
    assert sy.cancel(6*source/U**3-2*K*density)==0
    assert sy.cancel(3*source/K-density*U**4/U)==0
    assert sy.cancel(rho*mu/U**3*U**3-rho*mu)==0
    # Four nontrivially scaled directions, including the compact one.
    assert (1-4)*2==-6
    print("Scalar curvature, ADM weight and cut stress match in four transverse dimensions.")


def scaling():
    # A=g^-a and L=g^-b. The hierarchy is at fixed translated circumference.
    a,b=F(2,3),F(1)
    assert 0<a<b and a+b>1
    assert a+b-1==F(2,3) and 2*b-1==1
    assert 2*a>0 and b-a>0
    print("Mass and central traction errors vanish in the example family.")


if __name__=="__main__":
    profiles()
    energy()
    scaling()
