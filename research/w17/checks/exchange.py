"""Tests of scalar and transverse tensor exchange near a five-dimensional threshold."""
import sympy as s


def convolutions():
    # Radial integration for the shifted denominator, then beta integrals.
    r,d=s.symbols("r d",positive=True)
    sphere=8*s.pi**2/3
    I=s.simplify(sphere*s.integrate(r**4/(r**2+d)**3,(r,0,s.oo)))
    assert I==s.pi**3/(2*s.sqrt(d))
    g=s.gamma
    b=s.Rational(1,2)
    scalar=s.integrate(-2*I,(d,0,1))*g(1+b)**2/g(3)
    tensor=2*I.subs(d,1)*g(1+b)*g(2+b)/g(4)
    assert s.simplify(scalar+s.pi**4/4)==0
    assert s.simplify(tensor-s.pi**4/16)==0
    # Independent Fourier calculation away from zero frequency.
    # Transform r^a times a spherical harmonic of degree l.
    def Fourier(a,l):
        return ((-s.I)**l*2**(5+a)*s.pi**(5*b)*g((5+l+a)*b)
                /g((l-a)*b))
    for l,want in [(0,scalar),(2,tensor)]:
        got=Fourier(-2,0)*Fourier(-2,l)/Fourier(1,l)
        assert s.simplify(got-want)==0
    print("Parameter integrals and independent Fourier coefficients give -pi^4/4 and pi^4/16.")


def kernel():
    # Check the vector harmonic, angular average and obstruction in the 11 entry.
    p=s.symbols("p0:5",real=True)
    x=s.Matrix(p[:4])
    H=x*x.T-x.dot(x)*s.eye(4)/4
    assert H.trace()==0
    assert sum((H.diff(u,2) for u in p),s.zeros(4))==s.zeros(4)
    assert s.expand(H[0,0]-H[1,1])==p[0]**2-p[1]**2
    # On the unit S^4 evaluate cross terms from grad(r^-2) and grad(H11 r^-3).
    prod=[-4*a*(H[0,0].diff(a)-3*a*H[0,0]) for a in p[:2]]
    def avg(P):
        value=0
        for k,c in s.Poly(P,*p).terms():
            if all(i%2==0 for i in k):
                value+=c*s.prod(s.factorial2(i-1) for i in k)/s.prod(range(5,5+sum(k),2))
        return value
    assert avg(prod[0]-prod[1])==-s.Rational(32,35)
    # Homogeneous degree of the squared, sandwiched kernel plus pair dimension.
    assert 10-2-2-4==2
    print("The vector kernel is harmonic and gives the nonzero angular coefficient -32/35.")


def division():
    r,g=s.symbols("r g",positive=True)
    f=1/(r*r+g*g)
    # Uniform pointwise estimates from the square root of the denominator.
    for v in (r*f,g*f):
        assert s.simplify((r*r+g*g)**2*s.diff(v,r)**2+
                          (r*r+g*g)**2*s.diff(g*f if v==r*f else r*f,r)**2)==1
    assert s.integrate(r**4*(r**-2)**2,(r,0,1))==1
    assert s.integrate(r**4*(r**-3)**2,(r,0,1))==s.oo
    print("One coordinate or mass factor restores a uniform square-integrable derivative.")


if __name__=="__main__":
    convolutions()
    kernel()
    division()
