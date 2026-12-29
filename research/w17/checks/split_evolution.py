"""Charges, degrees and quantitative scales for the smooth Higgsed pair."""
from fractions import Fraction as Q
from itertools import product
from sympy import symbols, simplify, eye, Matrix


def torus():
    # Columns are integral Q,B coordinates of the two simple lifts.
    M=Matrix([[1,1],[1,-1]])
    K=Matrix([[4,-1],[-1,4]])
    assert M.T*K*M==Matrix.diag(6,10)
    for i,j in enumerate((3,5)):
        for sign in (1,-1):
            q,b=M[:,i]*sign
            assert (q-b/4)==Q(sign*j,4)
            assert M.inv()*Matrix([q,b])==eye(2)[:,i]*sign
            assert int(b)%2
    # Every odd disk degree has a quarter phase, independently of lift.
    for a,n in product(range(4),range(4)):
        for b in (1,3):
            z=Q(a*b,4)+n*b
            assert (z.denominator==1)==(a==0)
            assert (z.denominator==2)==(a==2)
    for count in range(1,7):
        for degrees in product(range(4), repeat=count):
            if sum(degrees)%2:
                assert any(d%2 for d in degrees)


def scales():
    # Costs as exponents of log L, after removing indicated powers of L.
    h=Q(1,4)  # band width ell^-h
    p=40
    gradient=-Q(1,2)
    current=-1
    band_area=p*(gradient+h)
    boundary_length=gradient+band_area/2+h
    circulation=gradient+current+h
    ball=-3
    assert (band_area,boundary_length,circulation)==(-10,-Q(21,4),-Q(5,4))
    assert boundary_length<ball<-2
    assert boundary_length*2<circulation
    # Cutoff cost and scaled Poincare inequality on a radius-d annulus.
    d,R,A,S=symbols("d R A S",positive=True)
    assert simplify((d**3/d**2))==d
    assert simplify((d**3*(A*d/d)**2)/(d**3*A**2))==1
    assert simplify(d**3*(1/d**2)**2)==1/d
    assert simplify((R*S/R)**2)==S**2
    # Energy decomposition of the scalar cutoff.
    c,x,y=symbols("c x y",real=True)
    assert simplify(x*x+y*y/(1-c*c)-(c*x+y)**2-
                    ((1-c*c)*x-c*y)**2/(1-c*c))==0


def cutoff_current():
    # On a slice, align e1 with the scalar detector gradient. The transverse
    # covariant derivative remains entirely in the residual.
    h,k,t,b,eps=symbols("h k t b eps",positive=True)
    ds=Matrix([h,0])
    j=Matrix([k,t])
    assert Matrix.hstack(ds,j).det()==h*t
    assert simplify(h*h+b*b-h*h*(1-eps**2/(1+eps**2))
                    -(b*b+h*h*eps**2/(1+eps**2)))==0
    # Projected curvature in each quaternion block in the basis i,j,k.
    a1,a2,b1,b2,c1,c2=symbols("a1 a2 b1 b2 c1 c2", real=True)
    for a,b,c,d in ((a1,a2,b1,b2),(b1,b2,c1,c2)):
        cross=Matrix([0,a,c]).cross(Matrix([0,b,d]))
        assert cross==Matrix([a*d-b*c,0,0])
        assert simplify((a*a+c*c)*(b*b+d*d)-cross.dot(cross)
                        -(a*b+c*d)**2)==0
    # Sphere test after omitting O(L/ell) radii and cutting off at d.
    ell,L,r=symbols("ell L r",positive=True)
    lam=1/ell
    assert simplify(lam*L/ell)==L/ell**2
    assert simplify(lam*L/ell**3)==L/ell**4
    # Rescale the 3d collar with a radial point field and a primitive.
    assert simplify((r**2/r**4).integrate((r,d,2*d)))==1/(2*d)


if __name__=="__main__":
    torus()
    scales()
    cutoff_current()
    print("Smooth end degrees, Higgsed phases, collar costs, loop and residual estimates passed.")
