"""Independent constraint normalizations, periodized length and holonomy checks."""
import sympy as s
import mpmath as mp


def strip():
    z=s.symbols("z")
    # Compact C^2 sample in a chart scaled by the inverse core width.
    f=s.Rational(35,32)*(1-z*z)**3
    assert s.integrate(f,(z,-1,1))==1
    F=s.integrate(f,(z,-1,z))
    assert s.diff(F,z).expand()==f.expand()
    # At center separation d>2 the integrated strip has a unit plateau
    # of length d-2 and reflected ramps of length 2.
    edge=s.integrate(F**2,(z,-1,1))
    factor=s.integrate(f**2,(z,-1,1))
    for d in [3,8,100]:
        assert 0<factor*(d-2+2*edge)<2*d
    print("A normalized two-core strip has zero net source and linear energy bound.")


def weights():
    u,v,k,r,m,n=s.symbols("u v k rho beta sigma",positive=True)
    j=s.symbols("j",positive=True)
    # k=kappa^2, m=beta and j is the squared reference three-form norm.
    V=k*r*n/4+j/16
    source=V*u+m/(8*u**3)
    density=r*n/u**4+m/(2*k*u**8)+j/(4*k*u**4)
    assert s.cancel(8*source/u**5-2*k*density)==0
    G=k/(8*s.pi)
    assert s.cancel(v*source/(2*s.pi*G)-v/u*density*u**6)==0
    cut=r*n+m/(2*k*u**4)+j/(4*k)
    assert s.cancel(cut-density*u**4)==0
    print("The ADM difference has the common u0/u weight. Cut area gives the stated powers.")


def length():
    def green(t):
        return 1/(2*mp.cosh(t/2))
    with mp.workdps(36):
        for ell in [mp.mpf(3),mp.mpf(7)]:
            def per(t):
                return sum(green(t+2*j*ell) for j in range(-30,31))
            exact=1+2*sum(j*ell/mp.sinh(j*ell) for j in range(1,31))
            actual=mp.quad(lambda t:per(t)**2,[-ell,0,ell])
            assert abs(actual-exact)<mp.mpf("1e-28")
    print("Two numerical periodizations agree with the exact image overlap sum.")


def loops():
    # Rotate the loop to the north axis. For a string at pole n use
    # -(n cross x) . dx /(4 pi (1-n.x)), in turns.
    with mp.workdps(40):
        poles=[mp.mpf("-0.28"),mp.mpf("0.28")]
        for center,r,count in [("0.28","0.18",1),("0","0.75",2),("0","0.1",0),
                               ("-0.39","0.22",1),("0.06","0.42",2)]:
            center,r=mp.mpf(center),mp.mpf(r)
            b,c=mp.sin(r),mp.cos(r)
            def pull(t):
                tot=0
                for pole in poles:
                    h,a=mp.sin(pole-center),mp.cos(pole-center)
                    # n=(h,0,a), x=(b cos t,b sin t,c)
                    tot-=(a*b*b-h*b*c*mp.cos(t))/(1-a*c-h*b*mp.cos(t))
                return tot/(4*mp.pi)
            phase=mp.quad(pull,[0,mp.pi,2*mp.pi])
            assert abs(phase-(1-c-count))<mp.mpf("1e-32")
    print("Off-center loop integrals recover area fraction minus zero, one or two units.")


if __name__=="__main__":
    strip()
    weights()
    length()
    loops()
