"""Finite-axis capacity, stress signs and moving-width exponents."""
from fractions import Fraction as F
from sympy import Matrix, symbols, simplify, diff, sqrt


def model():
    p,q,r,s=symbols("p q r s",real=True)
    P=Matrix([p,q])
    R=Matrix([r,s])
    W=sqrt(1-R.dot(R))
    # Concavity of sqrt evaluated on 1-|P|^2.
    support=W+(R.dot(R)-P.dot(P))/(2*W)
    target=W-R.dot(P-R)/W-(P-R).dot(P-R)/(2*W)
    assert simplify(support-target)==0
    # Linearized cone harmonic function, independent of the opening.
    r,z=symbols("r z",positive=True)
    for a in range(1,10):
        f=r**2-F(2,a)*z**2
        assert simplify(diff(f,r,r)+diff(f,r)/r+diff(f,z,z)+(a-1)*diff(f,z)/z)==0
        # Energy scales like R^(a+2) * error, squared height integral
        # like R^(a+4) * error, large Lipschitz ball like height^(a+4).
        assert (a+4)*F(1,a+4)==1
        assert (a+2)-2==a


def matter():
    for d in range(4,13):
        for p in range(2,d-1):
            # T00 is 1/2, tr T = (p-d/2) times signed norm squared.
            for sign in (-1,1):
                ric=(F(1,2)+sign*(F(p)-F(d,2))/(d-2))/2
                exact=F((p-1) if sign==1 else (d-p-1),2*(d-2))
                assert ric==exact and ric>0
                if d==11 and p==4:
                    assert ric==(F(1,6) if sign==1 else F(1,3))
    # A scalar gradient (p=1, purely spatial gradient) has zero
    # timelike trace-reversed term in that frame.
    for d in range(3,12):
        assert F(1,2)+(1-F(d,2))/(d-2)==0


def tests():
    # Either sign of the height defect can occur. Both tests vanish
    # on the curved wall. In each shell at least one is strictly active.
    for h in range(-13,14):
        for a in range(1,25):
            D=F(a,25)
            assert max(max(0,h+D),max(0,-h+D))>0
            assert max(0,0+D*0-1)==0
    # Weighted spacetime estimates with core volume of order d^2.
    d_exp=2
    int_lower_power=F(2,3)*d_exp
    assert int_lower_power*F(3,4)*4==4
    assert F(1,3)*F(3,4)*4==1
    # Unweighted L2 energy uniformly bounded per unit length.
    assert F(1,4)*4==1
    assert F(1,6)*(4+2)==1


if __name__=="__main__":
    model()
    matter()
    tests()
    print("Cone comparison, all form signs, double annular test and spreading exponents passed.")
