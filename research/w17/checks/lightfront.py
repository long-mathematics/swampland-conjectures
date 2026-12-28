"""Check the transverse light-front graviton matrix and the change of frames."""
from itertools import combinations
import sympy as s
import quadrupole as q
import ward_vertex as w


def pf(A):
    return A[0,1]*A[2,3]-A[0,2]*A[1,3]+A[0,3]*A[1,2]


def exterior(B,C):
    out={}
    for i,u in B.items():
        for j,v in C.items():
            if i&j:
                continue
            t=i|j
            z=sum((j%(1<<l)).bit_count() for l in range(8) if i&(1<<l))
            out[t]=out.get(t,0)+(-1)**z*u*v
    return {i:v for i,v in out.items() if v}


def frames(c,K):
    m,z,t=s.symbols("M Z t")
    O=c[3]*K/2
    a=c[0]+c[3]
    for u in (t,-t):
        L=(c[0]-u*O/(2*m))*(c[0]+u*K/(4*m))
        assert (L-c[0]-u*K*a/(4*m)).applyfunc(s.expand)==s.zeros(16)
        assert (L.T*(m*c[0]+z*c[9])*L-m*c[0]-z*c[9]-u*K/2).applyfunc(s.expand)==s.zeros(16)
    J=[8,10,12,14]
    assert pf(O.extract(J,J))/4==s.Rational(1,16)
    T=s.Matrix.hstack(*K.nullspace(),*a.nullspace())
    assert T.rank()==12
    U=K[:,[0,2,4,6]]
    W=a*U
    assert W.rank()==4 and T.T*W==s.zeros(16,4)
    assert W[J,:]==s.eye(4)
    p=s.Symbol("p",positive=True)
    # p=c_minus/c_plus
    V=s.diag(*([p]*8+[1]*8))*W
    assert V.T*V==s.zeros(4)
    assert V.H*V==2*(1+p**2)*s.eye(4)
    assert K*V==s.zeros(16,4)
    print("The frame change, 12 commuting directions and the 1/16 shift agree.")
    return O,U[8:,:],V,p


def spin(c,U):
    # Pi rotation in the 24 plane. Work in the dynamic Cl(8) factor.
    B=(c[2]*c[4])[8:,8:]
    assert pf(U.T*B*U)/4==-1
    I=s.eye(16)
    A=[s.Matrix(16,16,lambda a,b: s.nsimplify(q.gamma(i).get((a,b),0))) for i in range(8)]
    def cliff(u):
        return sum((v*t for v,t in zip(u,A)),s.zeros(16))
    R=I
    for i,j in combinations(range(8),2):
        if B[i,j]!=0:
            R=R*(I+B[i,j]*A[i]*A[j])
    R=R/4
    assert R*R.T.conjugate()==I
    assert all(R*A[i]==cliff(B[:,i])*R for i in range(8))
    W=I
    for j in range(4):
        W=W*cliff(U[:,j])
    assert W.rank()==1 and W**2==s.zeros(16)
    assert (W.H*W).trace()==256 and (W*R).trace()==-16
    print("The spin matrix has rank one, norm 16 and signed vector coefficient -8.")


def compare(K,Q,O,V,p):
    # Full fixed-kinematics vertex from the canonical Ward calculation.
    f=s.eye(16)[:,0]+s.eye(16)[:,1]
    e=s.eye(16)
    rows=s.Matrix.vstack(5*e[0,:]-4*e[7,:],-e[0,:]+e[1,:])
    vertex=w.vertex(K,Q,rows)
    U=K[:,[8,10,12,14,0,2,4,6]]
    assert U[::2,:]==s.eye(8)
    assert O==U*O[::2,::2]*U.T
    J={2**i+2**j:O[2*i,2*j]/2 for i,j in combinations(range(8),2) if O[2*i,2*j]}
    W={0:1}
    for v in V.subs(p,s.Rational(1,3)).columnspace():
        assert U*v[::2,:]==v
        W=exterior(W,{1<<i:v[2*i] for i in range(8)})
    assert len(W)==16 and W[240]==1
    for j in range(2):
        a={i:(v*f)[j] for i,v in vertex.items() if (v*f)[j]}
        # e^(-J/10) a e^(-J/10), with zero contractions.
        b=a.copy()
        for l in range(1,5):
            a={i:-v/(5*l) for i,v in exterior(J,a).items()}
            for i,v in a.items():
                b[i]=b.get(i,0)+v
        scale=[s.Rational(9,80),-s.Rational(1,8)][j]
        expect={i:v*scale for i,v in W.items()}
        if not j:
            expect[0]=5
        assert {i:v for i,v in b.items() if v}==expect
    print("Independent canonical vertices reduce to the predicted pure quadrupole.")


def scale():
    m,z,dm=s.symbols("m z dm",positive=True)
    a=s.sqrt(2)
    H=m*(3*m/4-dm/a-z)/(8*(m-z)**2)
    D=m*m-z*z
    dD=2*m*dm+z*z/a
    h=-8*(2*m/(m+z))**2*(H-s.Rational(1,16))/m**2
    assert s.factor(h-(a*dD-D)/D**2)==0
    # Positive covariant vector measures with longitudinal and transverse parts.
    x,y=s.symbols("x y",positive=True)
    r=(x+3*y)/4
    h=(y-x)/24
    assert s.expand(h+r/6)==y/6
    assert s.expand(r/18-h)==x/18
    print("The inverse mass-squared gap and both sharp radius inequalities agree.")


if __name__=="__main__":
    c=q.matrices()
    K,Q=q.soft(c,return_generators=True)
    O,U,V,p=frames(c,K)
    spin(c,U)
    compare(K,Q,O,V,p)
    scale()
