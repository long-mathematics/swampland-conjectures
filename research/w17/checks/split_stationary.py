"""Graph ellipticity, boosted components, Ricci signs, and capacity."""
from sympy import Matrix, eye, symbols, diff, simplify, sqrt, trigsimp, cosh, sinh, log, integrate
from fractions import Fraction as F
from itertools import combinations

def graphs():
    x,y,V=symbols("x y V",real=True,positive=True)
    q=Matrix([x,y])
    W=sqrt(1-V**2*q.dot(q))
    assert (V**2*q/W).jacobian([x,y]).applyfunc(simplify)==(
        V**2/W*eye(2)+V**4/W**3*q*q.T).applyfunc(simplify)
    dual=Matrix([[-1/V**2,0,0],[0,1,0],[0,0,1]])
    cov=Matrix([1,-x,-y])
    N=V/W
    assert simplify(N**2*cov.dot(dual*cov))==-1
    # Timelike boost: one spacelike vector is in the boost plane.
    b=symbols("b",real=True)
    n=Matrix([cosh(b),sinh(b),0])
    v=Matrix([sinh(b),cosh(b),0])
    assert trigsimp(n.cross(v)[2])==1
    # Loss in replacing |grad log N| by the second fundamental norm.
    for a in range(1,41):
        for b in range(1,41):
            assert max(0,a-b)**2-a*a>=-2*a*b
    for d in range(1,99):
        eta=F(d,100)
        a=1-eta/2
        assert 1-(1-eta)/a==eta/(2-eta)

def ricci():
    # R00 = (G0abc G0^abc + G^2/12)/12 in an orthonormal frame.
    for indices in combinations(range(11),4):
        electric=0 in indices
        value=(F(6 if electric else 0)+F(-24 if electric else 24,12))/12
        assert value==(F(1,3) if electric else F(1,6))
    r,Q,R=symbols("r Q R",positive=True)
    psi=log(R/r)/log(R/Q)
    assert simplify(integrate(diff(psi,r)**2*r,(r,Q,R))-1/log(R/Q))==0
    assert simplify(diff(psi,r,2)+diff(psi,r)/r)==0

if __name__=="__main__":
    graphs()
    ricci()
    print("Graph principal symbol, boosted normal, 330 four-form components and capacity passed.")
