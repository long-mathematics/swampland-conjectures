"""Independent exact checks for the threshold estimates in continuum.md."""
import sympy as s


def denominators():
    x,a,b,m,p2=s.symbols("x a b M p2",positive=True)
    w=x*(1-x)
    L=w*((p2+a**2)/x+(p2+b**2)/(1-x)-m**2)
    t=a+b
    assert s.cancel(L-(p2+(x*t-a)**2+w*(t**2-m**2)))==0
    star=(m**2+a**2-b**2)/(2*m**2)
    r2=(m**2-t**2)*(m**2-(a-b)**2)/(4*m**2)
    assert s.cancel(L-(p2+m**2*(x-star)**2-r2))==0
    assert s.cancel(m**2*star**2-r2)==a**2
    assert s.cancel(m**2*(1-star)**2-r2)==b**2
    assert s.expand(x*(1-x)**2+(1-x)*x**2-w)==0
    print("The overlap weight and both threshold denominators agree.")


def radial():
    # Uniform longitudinal fraction near a massive threshold. Unit sphere average.
    r=s.Symbol("r",positive=True)
    d=s.Symbol("d",positive=True)
    a=s.integrate(r**4*s.diff(1/(r**2+d),r)**2/5,(r,0,s.oo))
    assert s.simplify(a-s.pi/(8*s.sqrt(d)))==0
    # At a massless endpoint x proportional to r on any fixed interior cone.
    assert s.simplify(r**4*r**2*s.diff(1/r**2,r)**2)==4
    assert s.simplify(r**4*r*s.diff(1/r**2,r)**2)==4/r
    print("Massive radial derivative integral pi/(8 sqrt(d)). Soft weight removes a log.")


def angular():
    a,b,c=s.symbols("a b c",real=True)
    r2=a*a+b*b+c*c
    S=1/r2
    E=(a*a-b*b)/r2**s.Rational(3,2)
    cross=2*(s.diff(S,a)*s.diff(E,a)-s.diff(S,b)*s.diff(E,b))
    t,u=s.symbols("t u",positive=True)
    # On S^4 the squared projection on the 12 plane has density
    # 3/2 sqrt(1-t). The angle on that plane is uniform.
    g=s.expand(cross.subs(r2,1))
    assert not g.has(c)
    g=g.subs({a:s.sqrt(t)*s.cos(u),b:s.sqrt(t)*s.sin(u)})
    h=s.integrate(g,(u,0,2*s.pi))/(2*s.pi)
    avg=3*s.integrate(h*s.sqrt(1-t),(t,0,1))/2
    assert s.simplify(avg)==-s.Rational(64,35)
    print("Independent angular integral gives -64/35 for the two cross terms.")


def gaussian():
    # psi=sqrt(w) exp(-|p|^2) (1+eta*(p1^2-p2^2)). Divide by integral of exp(-2|p|^2).
    a,b,t,x,h=s.symbols("a b t x eta",real=True)
    w=x*(1-x)
    def expect(P):
        result=0
        for (i,j),coeff in s.Poly(P,a,b).terms():
            if i%2==0 and j%2==0:
                result+=coeff*s.factorial2(i-1)*s.factorial2(j-1)/4**((i+j)//2)
        return s.expand(result)
    A=1+h*(a*a-b*b)
    def moved(e):
        # Center the product of Gaussians at zero.
        return expect(A.subs(e,e+t/2)*A.subs(e,e-t/2))*s.exp(-t*t/2)
    diff=s.simplify(moved(a)-moved(b))
    assert s.simplify(diff-h*t*t*s.exp(-t*t/2))==0
    overlap=w*(x*diff.subs(t,t*(1-x))+(1-x)*diff.subs(t,-t*x))
    coef=s.integrate(s.diff(overlap,t,2).subs(t,0)/2,(x,0,1))
    def grad2(e):
        return expect((s.diff(A,e)-2*e*A)**2)
    rhs=s.integrate(-w*w*(grad2(a)-grad2(b))/2,(x,0,1))
    assert s.simplify(rhs-coef)==0 and s.simplify(coef-h/30)==0
    print("Shifted Gaussian and subtracted derivative give the same eta/30.")


if __name__=="__main__":
    denominators()
    radial()
    angular()
    gaussian()
