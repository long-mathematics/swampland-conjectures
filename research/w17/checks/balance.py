"""Test linearized force balance in two independent representations."""
import sympy as s
import mpmath as m


def spectra():
    m.mp.dps = 45
    for n in range(3, 22):
        h = m.mpf(1)/n
        P = [0]+[m.psi(1,h*j)-m.psi(1,1-h*j) for j in range(1,n)]
        dP = [0]+[m.psi(2,h*j)+m.psi(2,1-h*j) for j in range(1,n)]
        for j in range(1,n):
            w = m.expjpi(2*h*j)
            forc = sum(p*w**k for k,p in enumerate(P))
            pos = sum(p*(w**k-1) for k,p in enumerate(dP))
            assert abs(forc-(2j)*n**2*m.im(m.polylog(2,w))) < m.mpf('1e-35')
            assert abs(m.im(pos)) < m.mpf('1e-35') and m.re(pos)>0
            assert (abs(forc)<m.mpf('1e-35')) == (2*j==n)
            if 2*j<n:
                assert m.im(forc)>0
    print("Fourier and image-sum derivatives agree for 3 through 21 rods.")


def algebra():
    # Uniform size and centroid are fixed. The residual blocks act on sum-zero vectors.
    e = s.eye(5)
    T = s.Matrix.hstack(*(e[:,i]-e[:,4] for i in range(4)))
    A,B,X,Y = s.symbols("A B X Y")
    J = s.Matrix(5,5,lambda i,j: [0,A,B,-B,-A][(j-i)%5])
    K = s.Matrix(5,5,lambda i,j: [-2*(X+Y),X,Y,Y,X][(j-i)%5])
    assert s.factor((J*T)[:4,:].det()-5*(A*A-A*B-B*B)**2) == 0
    assert s.factor((K*T)[:4,:].det()-25*(X*X+3*X*Y+Y*Y)**2) == 0
    g = s.Matrix([[0,0,0,-1],[1,0,0,-1],[1,0,-1,0],[0,1,-1,0]])
    u = s.Matrix([1,2,2,1])
    b = s.Matrix.hstack(*(u-g**i*u for i in range(5)))
    d = s.Matrix(5,5,lambda i,j:int(i==j)-int((i-j)%5==1))
    assert b*s.ones(5,1) == 5*u
    assert abs((b*d*T).det()) == 125
    # A rod of half-length a has area density 4 pi a / kappa.
    a,W,L = s.symbols("a W L",positive=True)
    kap = s.exp(2*W-L)/(4*a)
    assert s.simplify(4*s.pi*a/kap-16*s.pi*a**2*s.exp(L-2*W)) == 0
    print("Five-rod size, position and phase blocks and area normalization checked.")


if __name__ == "__main__":
    algebra()
    spectra()
