"""Finite analytic and numerical controls for the Coulomb end of a neutral chain."""
from math import fsum, hypot
from fractions import Fraction as F
import mpmath as mp


# In an orthonormal zero-sum model p_j=sqrt(5)(e_j-e_{j+1}).
c = [10,-5,0,0,-5]
x = [F(2*j+1,10) for j in range(5)]
assert sum(c)==0
assert sum(c[(j-i)%5]*x[i]*x[j] for i in range(5) for j in range(5))==4


def cell(l):
    return sum(c[(j-i)%5]/(4*(l+x[j]-x[i])) for i in range(5) for j in range(5))


def forces():
    mp.mp.dps=40
    h=mp.mpf(1)/5
    tension = (2*mp.digamma(1)-mp.digamma(h)-mp.digamma(4*h))/(4*h*h)
    assert abs(tension-mp.mpf("31.8726070843454"))<mp.mpf("1e-12")
    for n in (50,500,5000):
        # n charges on each side of a gap.
        val = -fsum(min(i,2*n-i)*c[i%5]/(4*0.04*i*i) for i in range(1,2*n))
        assert abs(val-tension)<100/n**2
    print("Midplane interaction tends to",mp.nstr(tension,12),"in flat Coulomb units.")
    for l in (8,80,800):
        assert abs(l**3*cell(l)+2)<4/l**2
    # Independent direct closed radial-stress integral and explicit force sum.
    n=10
    def integrand(r):
        f=[[] for _ in range(2)]
        for j in range(-n,n):
            z=h*(j+mp.mpf('0.5'))
            t=2*(z*z+r*r)**mp.mpf('1.5')
            f[0].append(-z/t)
            f[1].append(r/t)
        def norm_sq(a):
            y=[sum(a[j::5]) for j in range(5)]
            return 5*sum((y[j]-y[j-1])**2 for j in range(5))
        return r*(norm_sq(f[0])-norm_sq(f[1]))/4
    num = mp.quad(integrand,[0,h,1,mp.inf])
    force = -sum(c[(j-i)%5]/(4*h**2*(j-i)**2) for i in range(-n,0) for j in range(n))
    assert abs(num-force)<mp.mpf("1e-30")
    print("Direct Maxwell traction agrees with the pair sum. Cell interaction starts at -2/l^3.")


def endpoints():
    # Vector m/sqrt(5) in the same coordinates as the p_j/sqrt(5).
    m=[float(x[j-1]-x[j]) for j in range(5)]
    assert abs(5*sum(a*a for a in m)-4)<1e-12
    for N in (400,1600,6400):
        R=N**0.5
        def point(r,z):
            a=[0.0]*5
            b=[0.0]*5
            for j in range(5):
                disps=[z-j/5-0.1-k for k in range(N)]
                a[j] = fsum(-d/(2*hypot(r,d)) for d in disps)
                b[j] = fsum(r/(2*hypot(r,d)**3) for d in disps)
            return ([a[j]-a[j-1] for j in range(5)],
                    [b[j]-b[j-1] for j in range(5)])
        a,_ = point(R,N/2)
        _,b = point(R,0)
        assert max(abs(t+u) for t,u in zip(a,m))<4/R**2
        assert max(abs(2*R*R*t-u) for t,u in zip(b,m))<2/R
    print("Finite midplane phases and endpoint fields recover opposite signed readings.")


if __name__=="__main__":
    forces()
    endpoints()
