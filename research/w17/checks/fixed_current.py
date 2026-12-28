"""Finite displacement comparison with an independent nonlinear resolvent test."""
from fractions import Fraction as F
import sympy as s
import mpmath as mp


def algebra():
    x,y,j,tau,n,k=s.symbols("x y j tau n k",positive=True)
    r=lambda a:s.sqrt(j*j+a*a*tau*tau)
    assert s.expand((r(n)-r(k))*(r(n)+r(k)))==(n*n*tau*tau-k*k*tau*tau)
    assert s.simplify(s.limit(j*(r(n)-j),j,s.oo)-n*n*tau*tau/2)==0
    B=(x*x+x*y+y*y)/(x*y)**3
    assert s.cancel(B*(x-y)+x**(-3)-y**(-3))==0
    K,L=s.symbols("K L",positive=True)
    assert s.cancel(2*s.sqrt(L)/(K/(8*s.pi))*K/(16*s.pi*s.sqrt(L))-1)==0
    print("Stack energy difference, inverse-cube secant and ADM factors agree.")


def discrete():
    # A positive inverse on a chain with a pole at vertex zero. The tension
    # difference is tiny relative to the common string term and field energy.
    with mp.workdps(85):
        size=8
        diag=lambda v:mp.diag(list(v))
        A=mp.eye(size)*3
        for i in range(size-1):
            A[i,i+1]=A[i+1,i]=-1
        source=mp.matrix([8,0,0,0,0,0,0,0])
        shape=mp.matrix([0,1,2,2,0,0,1,1])
        H=mp.matrix([0,1,2,3,1,0,1,0])/32
        beta=mp.matrix([1,3,4,2,1,2,1,1])/256
        j=mp.mpf("1e18")
        val=lambda n:mp.sqrt(j**2+n*n)/j/40
        V=lambda n:H+val(n)*shape

        def solve(n):
            M=A-diag(V(n))
            u=mp.matrix([2]*size)
            for _ in range(80):
                f=M*u-source-mp.matrix([b/a**3 for a,b in zip(u,beta)])
                if mp.norm(f)<mp.mpf("1e-78"):
                    return u
                D=M+diag(3*b/a**4 for a,b in zip(u,beta))
                u-=mp.lu_solve(D,f)
                assert min(u)>0
            raise AssertionError("Newton residual")

        x,y=solve(6),solve(1)
        P=A-diag(V(6))+diag(b*(u*u+u*v+v*v)/(u*v)**3
                            for u,v,b in zip(x,y,beta))
        psi=mp.lu_solve(P,source)
        lhs=mp.fdot(source,x-y)
        rhs=(val(6)-val(1))*mp.fdot(psi,diag(shape)*y)
        assert min(psi)>0 and 0<lhs<mp.mpf("1e-34")
        assert abs(lhs/rhs-1)<mp.mpf("1e-39")
    print("Nonlinear eight-site reciprocity holds to 39 relative decimal places.")


def exponents():
    c,a,d,L=F(-5,4),F(2,3),F(21,20),F(5,6)
    assert -c+1-4*a==F(-5,12)
    assert c+d==F(-1,5)
    assert -c-2*L==F(-5,12)
    assert F(1,2)<d
    assert 2-F(1,3)==F(5,3)
    print("The two local contamination powers are negative while the full cut fails.")


if __name__=="__main__":
    algebra()
    discrete()
    exponents()
