"""Two reducible projective factors, the real matrix subsector and its escaping scalar."""
from itertools import product
from fractions import Fraction as Q
from sympy import Matrix, I, eye, zeros, symbols, trace, simplify, expand, diff


def lattice():
    H=Matrix([[0,1],[1,0]])
    G=Matrix.diag(H,H)
    for p in (0,1):
        x=Matrix([1,-3,0,0])
        y=Matrix([0,p,1,-3])
        M=Matrix.hstack(x,y)
        assert M[[0,2],:]==eye(2)
        assert M.T*G*M==Matrix([[-6,p],[p,-6]])
        for a,b in product(range(-12,13),repeat=2):
            w=a*x+b*y
            if a or b:
                assert -(w.T*G*w)[0]>=5*(a*a+b*b)
        def h1(c):
            return -2-(c.T*G*c)[0]/2
        assert [h1(z) for z in (x,y,x+y,x-y)]==[1,1,4-p,4+p]
        X,Y=(x+y)/2,(x-y)/2
        assert -4*(X.T*G*X+Y.T*G*Y)[0]==24
        assert 28*(h1(2*X)+h1(2*Y))+64*(h1(X+Y)+h1(X-Y))+18-2*63==244
    # Every nondegenerate affine search in the proof uses codimension at most 3.
    assert 22-3>22//2
    # The reduction to a representative with one odd coefficient.
    for odd in (1,3,5,7):
        assert Q(odd**2-1,8).denominator==1


def matrices():
    a,b,c,d,t,x,y=symbols("a b c d t x y",real=True)
    J=Matrix([[0,-1],[1,0]])
    Y=I*Matrix.diag(1,-1)
    assert J*Y==-Y*J and Y**2==J**2==-eye(2)
    U=a*eye(2)+b*J
    V=c*eye(2)+d*J
    B=U+V*Y
    h=a*a+b*b+c*c+d*d
    assert (B.H*B).applyfunc(expand)==h*eye(2)
    assert (B*B.H).applyfunc(expand)==h*eye(2)
    assert (x*J*B-y*B*J-(x-y)*J*U-(x+y)*J*V*Y).applyfunc(expand)==zeros(2)
    M=Matrix.diag(B,t*eye(6))
    left=2*M*M.H
    right=M.T*M.conjugate()-M.H*M
    assert right.applyfunc(expand)==zeros(8)
    mu=left-trace(left)/8*eye(8)
    assert expand(trace(mu**2)-6*(h-t*t)**2)==0
    assert simplify(trace(M.H*M)-2*(h+3*t*t))==0
    assert simplify(x*x+y*y-(x-y)**2/2-(x+y)**2/2)==0
    # At V=0 real kinetic current matrices have only the plane rotation.
    for Z in (eye(2),J):
        for W in (U*Z.T-Z*U.T,U.T*Z-Z.T*U):
            assert W==W[1,0]*J
    # Potential gradient at V=0 maps the plane and spectators back into the ansatz.
    grad=(mu*M).subs({c:0,d:0})
    f2=a*a+b*b
    assert (grad-Matrix.diag(3*(f2-t*t)*U/2,(t*t-f2)*t*eye(6)/2)).applyfunc(expand)==zeros(8)


def instability():
    f,s,w,k,z,a,b=symbols("f s w k z a b",positive=True)
    W=k*(f*f+z*z-s*s)**2
    scalar_mass=diff(W,z,2).subs(z,0)/2
    lap_s=diff(W,s).subs(z,0)/6
    assert simplify(scalar_mass+3*lap_s/s)==0
    # Upper bound after integration by parts, on the worst cross-term sign.
    assert expand(7*a*a-3*b*b/2-(a*a+6*a*b-3*b*b)-6*(a-b/2)**2)==0
    # Truncated primitive for the capacity test.
    u=s/w
    from sympy import log
    F=log(w/s)-3*(1-u)+3*(1-u*u)/2-(1-u**3)/3
    assert simplify(diff(F,s)+(1-u)**3/s)==0
    L,l,m=symbols("L l m",positive=True)
    cost=L*m**2/l
    norm2=L**3/l**3
    assert simplify(cost/norm2-(l*m/L)**2)==0
    assert simplify((l*m/L)**2*norm2-cost)==0


if __name__=="__main__":
    lattice()
    matrices()
    instability()
    print("Both K3 types, spectra, currents, full moment squares and negative-mode estimates passed.")
