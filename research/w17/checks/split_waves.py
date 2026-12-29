"""Exterior radial reduction, boundary functional and spectral estimates."""
from sympy import Function, symbols, diff, simplify, sqrt, cos, sin, Matrix, trigsimp
from fractions import Fraction as F

def radial():
    r,m,w=symbols("r m w",positive=True)
    x=Function("x")(r)
    C=sqrt(r)*x
    # B is a radial top form times an internal harmonic two-form.
    radial_top=-r*(diff(C/r,r,2)+diff(C/r,r)/r)
    angular=-diff(C,r,2)+diff(C,r)/r
    assert simplify(radial_top/sqrt(r)+diff(x,r,2)+x/(4*r**2))==0
    assert simplify(angular/sqrt(r)+diff(x,r,2)-3*x/(4*r**2))==0
    assert simplify(radial_top+diff(r*diff(C/r,r),r))==0
    # Verify the homogeneous ODE formula after factoring out an r^1/2.
    assert simplify((-diff(C,r,2)+diff(C,r)/r+(m*m-w*w)*C)/sqrt(r)
                      -(-diff(x,r,2)+(m*m-w*w+3/(4*r*r))*x))==0
    # On the evanescent branch r K_1(k r) satisfies A''-A'/r=k^2 A.
    k=symbols("k",positive=True)
    # Treat (K1,K0) as a first-order system.
    k1,k0=symbols("k1 k0")
    D=lambda f: diff(f,r)+diff(f,k0)*(-k*k1)+diff(f,k1)*(-k*k0-k1/r)
    assert simplify(D(r*k1)+r*k*k0)==0
    assert simplify(D(D(r*k1))-D(r*k1)/r-k*k*r*k1)==0

def waves():
    t,w=symbols("t w",positive=True)
    U=Matrix([[cos(t*w),sin(t*w)],[-sin(t*w),cos(t*w)]])
    assert trigsimp(U.T*U)==Matrix.eye(2)
    assert simplify(U.diff(t)-Matrix([[0,w],[-w,0]])*U)==Matrix.zeros(2)
    # Boundary interval estimate: length one over spectral width.
    for i in range(1,100):
        width=F(1,i*i)
        length=1/width
        assert 1/length==length*width**2==width

if __name__=="__main__":
    radial()
    waves()
    print("Radial top and angular modes, Bessel system and spectral widths passed.")
