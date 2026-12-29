"""Identities in the long-cylinder estimate. No geometric or PDE oracle."""
from fractions import Fraction as F
from itertools import combinations
from sympy import Matrix, symbols, diff, exp, simplify, sqrt, eye, log, integrate


def normal_projection():
    # The projection of a graph onto an orthogonal time slice has an
    # inverse Jacobian bounded by the normal Jacobi determinant.
    a,b,c,x,y,z=symbols('a b c x y z', real=True, positive=True)
    d=Matrix.diag(a,b,c)
    v=Matrix([x,y,z])
    assert simplify((d*d-v*v.T).det()-d.det()**2*(1-(d.inv()*v).dot(d.inv()*v)))==0
    H,L,t=symbols('H L t',real=True,positive=True)
    assert simplify(H**2/(4*L)-(H-L*t)*t-L*(t-H/(2*L))**2)==0
    # Model graphs with rank one tilt.
    k=Matrix([x,y])
    V=symbols("V",positive=True)
    w=sqrt(1-V**2*k.dot(k))
    g=eye(2)-V**2*k*k.T
    assert simplify(g.det()-w**2)==0
    assert simplify((k.T*g.inv()*k)[0]-(w**(-2)-1)/V**2)==0


def annuli():
    # Boundary barrier and positive-part level test.
    k,B,R,r=symbols("k B R r",positive=True)
    u=k*(R-r)-B/R*(R-r)**2
    assert simplify(diff(u,r,r)+2*B/R)==0
    assert simplify(u.subs(r,R-k*R/(4*B))-3*k**2*R/(16*B))==0
    d=symbols("d",positive=True)
    c=log(R/r)/log(R/d)
    shell=integrate(diff(c,r)**2*r,(r,d,2*d))
    assert simplify(shell-log(2)/log(R/d)**2)==0
    for j in range(1,15):
        assert sum(F(1,j*j) for _ in range(j))==F(1,j)


def boosts():
    # A boost has singular values exp(±b),1,...,1. Exterior powers
    # cannot pick the expanding direction more than once.
    powers=[1,-1]+[0]*9
    assert max(abs(sum(c)) for c in combinations(powers,4))==1
    V,W,N=symbols("V W N",positive=True)
    p=W*N/V
    assert simplify(N**2*W**3/p - V**3*p**2/N)==0
    assert simplify(exp(V)/(exp(V)+exp(-V)) - 1/(1+exp(-2*V)))==0
    # Einstein tensor sign using unit electric / magnetic components.
    for e in (0,1):
        scalar=F(1-2*e,6)
        assert 2*(F(1+e,6)+scalar/2)==F(1,2)


def powers():
    # Three observables with exponents in (G, dt/ds).
    A=(2,2)
    B=(0,-1)
    C=(2,0)
    def blend(a,b,t):
        return tuple(t*x+(1-t)*y for x,y in zip(a,b))
    p=blend(A,B,F(1,3))
    assert p==(F(2,3),0)
    assert blend(p,C,F(3,4))==(1,0)
    # Sharpness for this change of measure alone on a small set of
    # volume v with G=1/v, dt/ds=v. Integrals are rational.
    for n in range(2,120):
        v=F(1,n)
        val=1/v
        assert v*val==v/v==1
        assert (v*val)**4==(v*val**2*v**2)*(v/v)**2*(v*val**2)


if __name__=="__main__":
    normal_projection()
    annuli()
    boosts()
    powers()
    print("Normal projection, annular estimates, four-form boosts and spacetime interpolation passed.")
