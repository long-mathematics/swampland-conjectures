"""Three-curvature of the bent exterior and the cost of changing the angle."""
import sympy as sp
from vacuum_cylinder import diagonal_ricci


def zero(expr):
    assert sp.factor(expr)==0,expr


def scalar():
    r,p,z=sp.symbols("r p z",positive=True)
    N=sp.Function("N")(r,z)
    f=sp.Function("f")(r,p,z)
    C=sp.Function("C")(r,p)
    g=[N**2,f**2,C**2]
    ric=diagonal_ricci([r,p,z],g)
    R=sum(ric[i,i]/g[i] for i in range(3))
    radial=(-(f.diff(r,2)/f+C.diff(r,2)/C)/N**2
            + N.diff(r)/N**3*(f.diff(r)/f+C.diff(r)/C))
    mixed=-(f.diff(r)*C.diff(r)/N**2+(C.diff(p)/f).diff(p))/(f*C)
    axial=-(N.diff(z,2)/N+f.diff(z,2)/f
            +N.diff(z)*f.diff(z)/(N*f))/C**2
    zero(R/2-radial-mixed-axial)


def back_sector():
    r,p,z,k,D,B,N=sp.symbols("r p z k D B N",positive=True)
    J=sp.Function("J")(p)
    a=1-D*J*(1+B*k*r)
    C=1+k*r*sp.cos(p)
    f=r*a
    zero(f.diff(r,2)+2*B*k*D*J)
    bracket=f.diff(r)*C.diff(r)/N**2+(C.diff(p)/f).diff(p)
    zero(bracket-k*(sp.cos(p)*(f.diff(r)/N**2-1/a)
                    +sp.sin(p)*a.diff(p)/a**2))
    # The radial-plane volume density is N*C*r*a. Compute the exact
    # Laplacian change for C and the angular profile as in the proof.
    A=sp.Function("A")(r,p,z)
    H=sp.Function("N")(r,z)
    U=sp.Function("U")(r,p,z)
    den=r*C*H*A
    lap=sum((den*U.diff(coord)/length**2).diff(coord)/den
            for coord,length in [(r,H),(p,r*A),(z,C)])
    flat=lap.subs({A:sp.Integer(1),H:sp.Integer(1)}).doit()
    change=((H**(-2)-1)*(U.diff(r,2)+(1/r+C.diff(r)/C)*U.diff(r))
            + (A.diff(r)/A-H.diff(r)/H)*U.diff(r)/H**2
            + (A**(-2)-1)*(U.diff(p,2)+C.diff(p)/C*U.diff(p))/r**2
            -A.diff(p)*U.diff(p)/(A**3*r**2)
            +(A.diff(z)/A+H.diff(z)/H)*U.diff(z)/C**2)
    zero(lap-flat-change)


def smooth_axis():
    D=sp.symbols("D",positive=True)
    r,p=sp.symbols("r p",positive=True)
    m=sp.Function("m")(r)
    N=1-D*m
    # K = -s''/s in arclength, s=(1-D)*r.
    f=(1-D)*r
    zero(-(f.diff(r)/N).diff(r)/(N*f)+D*m.diff(r)/(r*N**3))
    F=sp.Function("F")(p)
    q=(p-D*F)/(1-D)
    zero((1-D)*q.diff(p)-1+D*F.diff(p))


if __name__=="__main__":
    scalar()
    back_sector()
    smooth_axis()
    print("Bent three-curvature, signed angular term, conformal Laplacian and smooth disk passed.")
