"""Independent checks of the localized magnetic current and regulated energy."""
import mpmath as mp
from circle_frame import sy,I,O,chi,G,Z,cx,k,ev,x,theta,trans


def modes():
    p=x.col_join(ev(Z*(cx*k-chi)).T)
    mean=trans(theta)*x.col_join(O(8,1))
    jump=O(8,1).col_join(ev(chi).T)
    assert (G-I(16))*(p-mean)==jump
    assert sum((G**j*(p-mean) for j in range(5)),O(16,1))==O(16,1)
    # Integrate the step function on the five subintervals and sum its
    # Fourier series at y=Y/2. Work in the five cyclic image coefficients.
    with mp.workdps(35):
        for j in range(5):
            def pair(n):
                return 2*mp.sin(mp.pi*n/5)*mp.cos(2*mp.pi*n*j/5)/(mp.pi*n)
            partial=sum(pair(n) for n in range(1,501))
            s=mp.fsum((mp.sin(mp.pi*r/5)*mp.cos(2*mp.pi*r*j/5)*
                       (-mp.digamma(mp.mpf(r)/10))/(5*mp.pi))
                      for r in range(1,11))
            target=int(j==0)-mp.mpf(1)/5
            assert abs(s-target)<mp.mpf("1e-31")
            assert abs(partial-target)<mp.mpf(".002")
    print("The five transverse Fourier coefficients give the disk flux p minus its mean.")


def differential():
    # With volume dx1 dx2 dz dy and source -star J, the 124 and 123
    # components are i omega and i l respectively on h p times the interval.
    a,b,l,w=sy.symbols("a b l w",real=True)
    u=sy.Matrix([a,b,l,w])
    cur=sy.Matrix([0,0,-w,l])
    assert u.dot(cur)==0
    src=lambda i,j,k:-sum(sy.LeviCivita(v,i,j,k)*cur[v] for v in range(4))
    D=u.dot(u)
    F=lambda i,j:sum(u[v]*src(v,i,j) for v in range(4))/D
    assert sy.simplify(F(0,1)-(l*l+w*w)/D)==0
    assert sy.simplify(sum(F(i,j)**2 for i in range(4) for j in range(i+1,4))
                       -cur.dot(cur)/D)==0
    for i,j,k in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
        d=u[i]*F(j,k)+u[j]*F(k,i)+u[k]*F(i,j)
        assert sy.cancel(d-src(i,j,k))==0
    print("All Bianchi components, the flux sign and the energy multiplier agree.")


def kernels():
    with mp.workdps(36):
        for i,j in [(2,0),(3,1),(5,7)]:
            K,w=mp.mpf(i)/3,mp.mpf(j)/4
            s=mp.hypot(K,w)
            for L in [mp.mpf(2)/3,mp.mpf(9)]:
                green=lambda r:mp.exp(-s*r)/(2*s)
                kernel=lambda t:(w*w*t/s**2+K*K*(-mp.expm1(-s*t))/s**3)
                direct=L-2*K*K*mp.quad(lambda r:(L-r)*green(r),[0,L])
                diff=1-2*K*K*mp.quad(green,[0,L])
                mid=1-2*K*K*mp.quad(green,[0,L/2])
                assert abs(direct-kernel(L))<mp.mpf("1e-31")
                assert abs(diff-mp.diff(kernel,L))<mp.mpf("1e-31")
                assert abs(mid-(w*w+K*K*mp.exp(-s*L/2))/s**2)<mp.mpf("1e-31")
        # At any transverse source point of the regulator the disk tail
        # is bounded by the point tail at distance R-b.
        for d in [mp.mpf(1)/3,mp.mpf(3),mp.mpf(15)]:
            mass=mp.quad(lambda v:mp.exp(-v-d*d/(4*v)),[0,1,mp.inf])
            assert abs(mass-d*mp.besselk(1,d))<mp.mpf("1e-29")
            assert 0<mass<2*mp.exp(-d/mp.sqrt(2))
    print("Segment energy, derivative, midpoint, and radial heat tails checked.")


if __name__=="__main__":
    modes()
    differential()
    kernels()
