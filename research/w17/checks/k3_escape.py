"""Radial identity, infinitesimal gauge and coefficient tests for nonlinear escape."""
from sympy import symbols, Matrix, I, eye, expand, simplify, diff, exp
import sys


def radial():
    # t=log r and direct Euler derivatives.
    t,k,l=symbols("t k l",positive=True)
    b,f,s=symbols("b f s")
    B,F,S=symbols("B F S")
    x=[b,f,s]
    y=[B,F,S]
    r=exp(t)
    rhs=[2*B+2*r**2*f*f*b/k,b*b*f+2*l*r*r*(f*f-s*s)*f,
         2*l*r*r*(s*s-f*f)*s/3]
    def dt(h):
        return diff(h,t)+sum(diff(h,u)*v+diff(h,v)*a for u,v,a in zip(x,y,rhs))
    M=k*B*B/(2*r*r)
    V=l*r*r*(f*f-s*s)**2
    L=M+V+F**2+3*S**2+b*b*f*f
    for u,v in zip(x,y):
        assert simplify(dt(diff(L,v))-diff(L,u))==0
    H=sum(v*diff(L,v) for v in y)-L
    assert simplify(dt(H)-2*(M-V))==0
    assert simplify(rhs[1]-rhs[2]-b*b*f-2*l*r*r*(f+s)*(f+s/3)*(f-s))==0
    # Radial scalar Hessian after removing the two equation terms.
    u,v,a=symbols("u v a",real=True)
    delta=l*((f+a*u)**2-(s+a*v)**2)**2
    assert expand(diff(delta,a,2).subs(a,0)/2-
                  2*l*(f*f-s*s)*(u*u-v*v)-4*l*(f*u-s*v)**2)==0


def algebra():
    J=Matrix([[0,-1],[1,0]])
    Y=I*Matrix.diag(1,-1)
    Q=[eye(2),J,Y,J*Y]
    for A in Q:
        for B in Q:
            left=A*B.H-B*A.H
            right=B.H*A-A.H*B
            assert left.trace()==0 and left.H==-left
            assert left in [0*J]+[s*2*q for q in Q[1:] for s in (1,-1)]
            real=right+right.conjugate()
            assert real==real[1,0]*J
    # A noncommuting parameter and component for the coefficient identity.
    P,Q0,R,S=symbols("P Q R S", real=True)
    X=Matrix([P,Q0])
    Z=Matrix([R,S])
    assert expand((X.T*J*Z+Z.T*J*X)[0])==0
    for n in range(2,161):
        # Antisymmetrize the term with coefficient b^2 in the Noether identity.
        for a in range(1,n):
            b=n-a
            assert b*b-a*a==n*(b-a)
    # Lower bound for the inverse after adding n^2 sigma^2.
    assert all(4*(n*n-1)>=3*n*n for n in range(2,161))


def scales():
    r,k,L,v,c=symbols("r k L v c",positive=True)
    assert simplify((r*k)**2/k**4-r**2/k**2)==0
    assert simplify((v*(k-c/v)+c)/k-v)==0
    assert simplify(8*v*v*(k-c/v)/k**2-8*v*v/k+8*v*c/k**2)==0
    # Compact longitudinal correction to electric Gauss.
    t,h=symbols("t h")
    g=t*(1-t*t)**6
    assert g.subs(t,1)==g.subs(t,-1)==0
    assert expand(diff(-h*g,t)+h*diff(g,t))==0


def profile():
    """Optional diagnostic only. Requires NumPy and SciPy."""
    import numpy as np
    from scipy.integrate import solve_bvp, simpson
    def rhs(x,y):
        r=np.exp(x)
        b,B,f,F,s,S=y
        return np.array([B,2*B+2*(r*f)**2*b,F,b*b*f+2*r*r*(f*f-s*s)*f,
                         S,(2./3)*r*r*(s*s-f*f)*s])
    def bc(u,v):
        return np.array([2*u[0]-u[1]-2,u[2]-u[3],u[5],
                         v[0],v[2]-v[4],v[3]+3*v[5]-4])
    for end in (3,4):
        x=np.linspace(-10.,end,241)
        r=np.exp(x)
        b=np.exp(-r**2/2)
        y=np.array([b,-r*r*b,np.arcsinh(r),r/np.sqrt(1+r*r),
                    .5*np.log(1+r*r)+np.log(2),r*r/(1+r*r)])
        z=solve_bvp(rhs,bc,x,y,tol=1e-7,max_nodes=8000)
        assert z.success
        t=np.linspace(-10.,end,4001)
        r=np.exp(t)
        b,B,f,F,s,S=z.sol(t)
        m=simpson(.5*(B/r)**2,x=t)
        p=simpson((r*(f*f-s*s))**2,x=t)
        q=2*simpson((r**4+2*r*r*(f*f-s*s))*np.exp(-r*r),x=t)
        print("outer log radius",end,"s(0), constant, M, V, M-V, trial quotient",
              s[0],f[-1]-end,m,p,m-p,q)
        assert abs(m-p-2)<1e-5 and q<-.4


if __name__=="__main__":
    radial()
    algebra()
    scales()
    print("Logarithmic profile, virial, quaternion currents, constraint recursion and scaling passed.")
    if "--profile" in sys.argv:
        profile()
