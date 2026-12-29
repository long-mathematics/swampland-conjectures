"""Einstein reduction, radial Maxwell duality and the two indistinguishable readings."""
import sympy as sp


def zero(expr):
    assert sp.simplify(expr)==0, expr


def reduction():
    b,c=sp.symbols("b c", real=True)
    a=1/sp.sqrt(3)
    phi=-sp.sqrt(3)*(2*b+c)/2
    eta=3*b
    zero(6*b**2+c**2+(6*b+c)**2/2-2*(phi**2+eta**2))
    zero((6*b+c)-4*b+2*a*phi)
    J=sp.diag(*([sp.Matrix([[0,1],[-1,0]])]*3))
    assert J*J.T==sp.eye(6)
    zero((J*J.T).trace()/2-3)
    # |F|^2 in form notation has a factor 1/2.
    zero(-sp.Rational(3,4)+(sp.sqrt(3)/2)**2)
    k=sp.Symbol("k")
    zero((2*(phi**2+eta**2)).subs({b:k,c:-8*k})-72*k**2)
    nu,P,N=sp.symbols("nu P N",positive=True)
    # x=P*nu*r and e^gamma=N/nu in area coordinates.
    zero((P*nu)**2*(N/nu)**2-P**2*N**2)


def dual():
    t,r=sp.symbols("t r",positive=True)
    u,w=sp.Function("u")(t,r),sp.Function("w")(t,r)
    Xr=r*sp.exp(-2*u)*w.diff(t)
    Xt=r*sp.exp(-2*u)*w.diff(r)
    def box(f):
        return f.diff(t,2)-f.diff(r,2)-f.diff(r)/r
    zero((Xr.diff(t)-Xt.diff(r))*sp.exp(2*u)/r
         -box(w)+2*(u.diff(t)*w.diff(t)-u.diff(r)*w.diff(r)))
    zero(sp.exp(2*u)*(Xt**2-Xr**2)/r**2
         +sp.exp(-2*u)*(w.diff(t)**2-w.diff(r)**2))
    zero(sp.exp(2*u)*(Xr**2+Xt**2)/r**2
         -sp.exp(-2*u)*(w.diff(r)**2+w.diff(t)**2))
    zero(Xr+Xt-r*sp.exp(-2*u)*(w.diff(t)+w.diff(r)))
    # Integrate along the outgoing characteristic from t-x to t.
    # A=t-x+1>0, radius r=x. Factor the result at small r.
    A=sp.symbols("A", positive=True)
    expr=(sp.sqrt(A+2*r)-sp.sqrt(A))**2/(2*sp.sqrt(A+2*r))
    zero(expr.diff(r)-r/(A+2*r)**sp.Rational(3,2))
    zero(expr-2*r**2/((sp.sqrt(A+2*r)+sp.sqrt(A))**2*sp.sqrt(A+2*r)))


def readings():
    J=sp.Matrix([[sp.Rational(1,32),0],[0,sp.Integer(1)]])
    # Coefficients of 1, sqrt(2), sqrt(3), sqrt(6).
    t=sp.symbols("t")
    x=sp.sqrt(2)+sp.sqrt(3)
    assert sp.Poly(sp.minpoly(x,t),t).degree()==4
    assert J.det()!=0
    m,n=sp.symbols("m n",integer=True)
    value=(m/32+sp.sqrt(2)*n)*sp.sqrt(3)
    zero(sp.expand(value)-sp.sqrt(3)*m/32-sp.sqrt(6)*n)
    # The boundary potential and signed disk flux after an annular addition.
    f,g,h,j=sp.symbols("f g h j")
    zero((f*h+g*j).subs({h:1,j:1})-f-g)
    zero((f*h+g*j).subs({h:1,j:0})-f)


if __name__=="__main__":
    reduction()
    dual()
    readings()
    print("Kahler reduction, radial duality, outgoing integration and shifted readings passed.")
