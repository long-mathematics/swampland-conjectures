"""Pointwise identities and integral checks for soft-cloud.md."""
import sympy as s


def recoil():
    x,A,p,P,L=s.symbols("x A p P L",positive=True)
    D=(L+(p+P)**2)/(A-x)+p*p/x-(L+P*P)/A
    square=x*L/(A*(A-x))+A*(p+x*P/A)**2/(x*(A-x))
    assert s.cancel(D-square)==0
    assert s.simplify(s.diff(D,p)-(2*(p+P)/(A-x)+2*p/x))==0
    print("Recoil and its transverse form derivative agree.")


def soft():
    x,h,cut=s.symbols("x h cut",positive=True)
    # p^2=x(h-x), d^4p/pi^2=p^2 d(p^2)
    density=x*(h-x)*s.diff(x*(h-x),h)
    assert s.integrate(density/x,(x,0,h))==h**3/6
    def integrate(F):
        return s.simplify(s.integrate(s.integrate(density*F,(x,0,h)),(h,cut,1)))
    assert integrate(1/(x*h**2))==s.Rational(1,12)*(1-cut**2)
    assert integrate(x/(x**2*h**3))==s.Rational(1,6)*(1-cut)
    assert integrate(1/(x**2*h**3))==-s.log(cut)/2
    print("Number and transverse size bounds converge. Omitting the weight gives a logarithm.")


def center():
    for count in range(1,9):
        x=s.symbols("x:"+str(count))
        b=s.symbols("b:"+str(count))
        A=1-sum(x)
        avg=sum(w*t for w,t in zip(x,b))
        full=A*avg**2+sum(w*(t-avg)**2 for w,t in zip(x,b))
        assert s.expand(full+avg**2-sum(w*t*t for w,t in zip(x,b)))==0
        # Hessian of the overlap with core recoil.
        shifts=[[int(i==j)-x[j] for j in range(count)] for i in range(count)]
        B=s.Matrix(shifts)
        X=s.diag(*x)
        y=s.Matrix(x)
        assert (B.T*X*B+A*y*y.T-X+y*y.T).applyfunc(s.expand)==s.zeros(count)
    print("The center subtraction agrees in both positions and relative momenta.")


def branch():
    g,b,C,t,u=s.symbols("g b C t u",positive=True)
    bound=s.simplify(g*g*(u/b**2+s.integrate(C/t**3,(t,g,b))))
    assert s.limit(bound,g,0)==C/2
    print("A uniform moment bound C gives weak-coupling limsup of inverse gap at most C/2.")


if __name__=="__main__":
    recoil()
    soft()
    center()
    branch()
