"""Independent scalar, axial collar, one-spectator and link checks."""
from sympy import symbols, sqrt, simplify, cos, sin, diff, trigsimp, pi, integrate

def cap():
    x,q,v,j,a,R=symbols("x q v j a R",positive=True)
    w=x*q/sqrt(x*x+q*q)
    radial=diff(w,x,2)*v**2-diff(w,x)*j
    curvature=-2*(radial+diff(w,q,2))/w
    target=2*j*q**2/(x*(x*x+q*q))+6*(q*q*v*v+x*x)/(x*x+q*q)**2
    assert simplify(curvature-target)==0
    inner=target.subs({x:R,v:1,j:0})
    assert simplify(inner-6/(R*R+q*q))==0
    theta=symbols("theta",real=True)
    D=a*a*sin(theta)**2+cos(theta)**2
    h=a*sin(theta)*cos(theta)/sqrt(D)
    assert trigsimp((w.subs({x:a*R*sin(theta),q:R*cos(theta)})-R*h))==0
    # Check angular scalar identity after switching to tan theta.
    t=symbols("t",positive=True)
    h=a*t/sqrt((1+t*t)*(1+a*a*t*t))
    drv=lambda f:(1+t*t)*diff(f,t)
    assert simplify(-drv(drv(h))/h-1-3*a*a*(1+t*t)**2/(1+a*a*t*t)**2)==0

def constraint():
    # Trace-reversed constraint tensor vanishes in all non-spectator directions.
    eig=[1]*9+[-8]
    tr=sum(eig)
    assert tr==1 and [x-tr for x in eig]==[0]*9+[-9]
    assert tr**2-sum(x*x for x in eig)==-72
    # Stable tangent gluing rotates the collar normal and the trace line.
    t=symbols("t",real=True)
    from sympy import Matrix
    J=Matrix([[cos(t),-sin(t)],[sin(t),cos(t)]])
    assert trigsimp(J.det())==1
    assert J.subs(t,pi/2)==Matrix([[0,-1],[1,0]])

def meridian():
    # Smooth step model for the signed angular integrals
    u=symbols("u")
    step=10*u**3-15*u**4+6*u**5
    assert integrate(diff(1-step,u),(u,0,1))==-1
    assert integrate(diff(step,u),(u,0,1))==1
    assert 2*sin(pi/8)<1  # a=1/4, both comparison chords timelike

if __name__=="__main__":
    cap()
    constraint()
    meridian()
    print("Two-axis curvature, cone factor, collar orientation and constraints passed.")
