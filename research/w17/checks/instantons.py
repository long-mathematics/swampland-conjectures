"""Super-orbit kernels, low-energy transport and singularity controls."""
import sympy as s
import quadrupole as q


def common_kernel(c):
    I=s.eye(16)
    N=c[1]+s.I*c[2]
    P=I+c[9]
    assert P.rank()==8 and P.col_join(N).rank()==12
    # Orthogonal complex null vectors in the time-extended central algebra.
    for t in [s.Rational(1,2),2,3*s.I]:
        a=P+t*N
        b=P-t*N
        assert a.rank()==b.rank()==8 and a.col_join(b).rank()==12
        assert a.col_join(b).col_join(N).nullspace()==P.col_join(N).nullspace()
    # Two non-collinear null directions at a generic four-point configuration.
    assert P.col_join(I-c[9]).rank()==16
    print("Eight shared two-point and four shared three-point annihilators.")


def transport():
    # A null sector and two positive energy sectors, including noncommuting X.
    s1=s.Matrix([[0,1],[1,0]])
    s2=s.Matrix([[0,-s.I],[s.I,0]])
    D=s.diag(0,1,3)
    S=s.kronecker_product(D,s1)
    T=s.kronecker_product(D,s2)
    H=S*S
    assert H==T*T and S*T+T*S==s.zeros(6)
    J=s.I*s.kronecker_product(s.diag(0,1,1),s1*s2)
    assert J.H==J and H*J==s.I*S*T and J*J==s.diag(0,0,1,1,1,1)
    X=s.Matrix(6,6,lambda i,j: 2*(i+j)+s.I*(i-j) if (i+j)%2==0 else 0)
    assert X.H==X and H*X!=X*H
    Z=T*X-X*T
    R=(s.eye(6)+H).inv()
    A=R*H
    dot=(R*s.I*(S*Z+Z*S)*R).applyfunc(s.expand)
    B=J*X*R
    C=s.I*R*(T*X*S-S*X*T)*R
    assert dot.H==dot and dot==(A*B+B.H*A+C).applyfunc(s.expand)
    assert C[:2,:]==s.zeros(2,6) and dot[:2,2:]!=s.zeros(2,4)
    P=s.diag(1,1,1,1,0,0)
    Dhigh=s.diag(0,0,0,0,s.Rational(10,9),s.Rational(10,9))
    F=Dhigh*dot*(s.eye(6)+P)/2
    assert (dot-P*dot*P-A*F-F.H*A).applyfunc(s.expand)==s.zeros(6)
    print("The transported derivative and high-block elimination agree at a zero eigenvalue.")


def singular(c):
    t=s.Symbol("t",positive=True)
    W=s.eye(16)
    for i in range(1,9):
        W=W*c[i]
    W=W/(128*t**7)
    for i in range(1,9):
        W=t*(c[i]*W+(-1)**i*W*c[i])
    assert W==s.diff(t*t,t)*s.eye(16)
    print("A singular primitive produces the lifting H=t^2 despite the pointwise eight-charge identity.")


if __name__=="__main__":
    c=q.matrices()
    common_kernel(c)
    transport()
    singular(c)
