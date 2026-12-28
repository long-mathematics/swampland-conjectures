"""Checks for the fixed-coupling extension and logarithmic capacity trial."""
import sympy as s
import mpmath as mp


def calibration():
    t,r,f,alpha,q=s.symbols("theta r f alpha q",positive=True)
    M=s.Function("M")
    D=alpha/(1-M(r*t))
    sig=alpha*s.diff(D,t)/(D**3*f)
    target=r*(s.diff(M(q),q).subs(q,r*t))/(D*f)
    assert s.simplify(sig-target)==0
    # The pure transverse mu average contributes lambda/(2 pi Y).
    V=10*q**3-15*q**4+6*q**5
    assert s.integrate(s.diff(V,q),(q,0,1))==1
    G,Y,tau=s.symbols("G Y tau",positive=True)
    eps=8*s.pi*G*tau/(2*s.pi*Y)
    assert s.simplify(Y*eps/(4*G)-tau)==0
    a,b,U,dbar,c,x,m=s.symbols("a b U dbar c x m",positive=True)
    actual=(x*m+b/2-dbar)+c*U-x*m-b/(2*U)
    assert s.cancel(actual-(c-dbar+c*(U-1)+b*(1-1/U)/2))==0
    assert s.summation(2*Y**2/(12*s.pi**2*q**2),(q,1,s.oo))==Y**2/36
    print("Density calibration, leading mass, both barriers and circle inverse checked.")


def capacity():
    t,t0,r,a=s.symbols("theta t0 r a",positive=True)
    H=s.log(t0*r/a)
    trial=s.log(t0/t)/H
    assert s.simplify(trial.subs(t,t0))==0
    assert s.simplify(trial.subs(t,a/r))==1
    assert s.simplify(s.integrate(t*s.diff(trial,t)**2,(t,a/r,t0))-1/H)==0
    assert s.simplify(r*s.diff(trial,r)+trial/H)==0
    with mp.workdps(30):
        A,nu=mp.mpf(20),mp.mpf(".46")
        for L in [mp.mpf("1e4"),mp.mpf("1e10"),mp.mpf("1e30")]:
            ell=mp.log(L/A)/(2*nu)
            def integrand(z):
                y=L*mp.exp(-2*nu*z)
                return y/mp.log(y)
            num=2*mp.quad(integrand,[0,ell])
            exact=(mp.ei(mp.log(L))-mp.ei(mp.log(A)))/nu
            assert abs(num/exact-1)<mp.mpf("1e-25")
            assert num<2*L/(nu*mp.log(L))
    print("The angular capacity integral and exponential-envelope estimates agree.")


if __name__=="__main__":
    calibration()
    capacity()
