"""Radial and axial matching, magnetic estimates and fixed-vacuum scalings."""
import sympy as s
from vacuum_cylinder import diagonal_ricci


def zero(f):
    assert s.simplify(f)==0,f


def tapers():
    r,z,theta,nu=s.symbols("r z theta nu",positive=True)
    coords=[r,theta,z]
    v=s.Function("v")(r,z)
    N=s.Function("N")(r)
    g=[s.exp(-12*v)*N**2,s.exp(-12*v)*nu**2*r**2,1]
    ric=diagonal_ricci(coords,g)
    dens=s.exp(-12*v)*nu*N*r
    lap=sum((dens*v.diff(c)/g[i]).diff(c) for i,c in enumerate(coords))/dens
    norm=sum(v.diff(c)**2/g[i] for i,c in enumerate(coords))
    R=sum(ric[i,i]/g[i] for i in range(3))-12*lap-42*norm
    target=s.exp(12*v)/N**2*(2*N.diff(r)/(r*N)-42*v.diff(r)**2)
    zero(R-target-12*v.diff(z,2)+114*v.diff(z)**2)
    U=s.Function("U")(z)
    vol=dens*s.exp(6*v)
    zero((vol*U.diff(z)).diff(z)/vol-U.diff(z,2)+6*v.diff(z)*U.diff(z))
    N=s.Function("N")(r,z)
    g=[N**2,nu**2*r**2,1]
    ric=diagonal_ricci(coords,g)
    zero(sum(ric[i,i]/g[i] for i in range(3))
         -2*N.diff(r)/(r*N**3)+2*N.diff(z,2)/N)


def scales():
    M,B,F,c,L,r,H=s.symbols("M B F c L r H",positive=True)
    A=B*M*F
    p=M**s.Rational(5,2)
    radius=c*p/(4*s.pi*A**3)
    zero(radius*A-c*s.sqrt(M)/(4*s.pi*B**2*F**2))
    zero(p**2/A**6-1/(M*B**6*F**6))
    zero(M**(-12)*(M**7)**2-M**2)
    zero(M**12*M**(-14)-M**(-2))
    zero((M**12)**2*(M**(-2))**2*M**(-14)*M**(-14)-M**(-8))
    zero((B**(-8)*p**2/((H*s.sqrt(L))**2*r**2))/(B**(-2)/(L*r))
         -p**2/(B**6*H**2*r))
    zero(A**2/(M*F)**2-B**2)
    # Abstract coefficient in the radial budget under logarithmic stretching.
    t,d=s.symbols("t d",positive=True)
    cutoff=s.Function("u")
    arg=s.log(r/(2*M**7))/d
    val=s.log(M)*cutoff(arg)
    zero(r*val.diff(r)**2*r*d-s.log(M)**2/d*cutoff(t).diff(t).subs(t,arg)**2)


def residues():
    from math import gcd
    for b in list(range(1,300))+[1001,65536,10**10+7]:
        for j in [3,17,31,99,10**7]:
            # M=j^2 lets us use exact integer arithmetic.
            p=j**5+(1-j**5)%b
            assert j**5<=p<j**5+b and gcd(p,b)==1
            assert (p-1)%b==0
            if b==32:
                assert gcd(25*p,b)==1
    for n in range(1,4096):
        b=n+1
        assert n%b!=0


if __name__=="__main__":
    tapers()
    scales()
    residues()
    print("Common vacuum, two tapers, magnetic scales and primitive residues passed.")
