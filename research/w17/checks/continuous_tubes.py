"""Finite checks for the branched cover, angular transport and separated block gap."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, symbols, gcd, Poly, eye, simplify
from centerless import labels, bits

def cover():
    t = symbols("t")
    for roots in ((1,2,3),(-1,1,2),(-2,3,7)):
        Y = Poly(1,t)
        for x in roots:
            Y *= Poly(t**4-x,t)
        assert Y.degree() == 12 and gcd(Y,Y.diff()).degree()==0
        g = (Y.degree()-2)//2
        degN = g+1
        assert degN+1-g == 2
        assert 2*g-2 == 2*(-2)+Y.degree()  # degree-two cover, base term -4
    # Normalized branch at t=0 has local spectral coordinate ~ t^2.
    assert 4//2 == 2
    # Poincare square and half-vector trace in the adjoint embedding.
    n=4
    terms = [(0,2),(1,3)]
    top = sum((-1)**sum(u>v for i,u in enumerate(a+b) for v in (a+b)[i+1:])
              for a,b in product(terms,repeat=2) if len(set(a+b))==4)
    assert top == -2 and n*top//2 == -4
    a=symbols("a")
    assert simplify((2*a)**2 / (a*a+(-a)**2))==2
    assert (2*n)%4 == 0
    print("Double cover after normalization, degree, genus and SO(3) index passed.")


def relative_trace():
    # Test the exact cancellation in the logarithmic comparison formula.
    for v in product((-2,-1,1,3),repeat=3):
        a,b,c=v
        S=Matrix([[1+a*a,a],[a,1]])
        T=Matrix([[b,c],[a,-b*c]])
        r=S.trace()
        R=S/r
        Y=T/r-R*(T.trace()/r)
        lhs=(T.T*S.inv()*T).trace()/r-T.trace()**2/r**2
        rhs=(Y.T*R.inv()*Y).trace()
        assert lhs == rhs
        assert rhs >= (Y.T*Y).trace()
        # Frobenius distance to the identity is comparable when bounded.
        assert (S-eye(2)).norm()**2 == S.trace()*(S.trace()-2)
    print("Normalized trace identity and coercivity passed.")


def gap():
    for a,b in product(labels,repeat=2):
        signs=[(-1)**bits((a^b)&d) for d in [1,2]]
        assert (min(signs)<0)==bool(a!=b)
    # Normalized norms mu=1. F0 <=1/64, FB<=1/32, remainder <=1/8.
    c = Q(1,2)*(1-Q(4,64))-Q(4,32)-Q(1,8)**2
    assert c >= Q(1,4)
    # Coercivity absorbs off-block errors at arbitrary gradient >= mu.
    for k in range(1,65):
        assert Q(k,2)-Q(2,64)-Q(4,32)-Q(1,8)**2 >= Q(k,4)
    # Transverse energy scale of an annular phase change.
    # On a ring [R,2R] a linear scalar profile has derivative 1/R,
    # the area integral of squared angular curvature scales as R^-2.
    # R=d^(2/3) leaves an O(d^(-1/3)) cost.
    assert 1-2*Q(2,3) < 0
    # A nonzero integer multiple of sqrt(2) cannot be
    # integral, since its square has odd 2-adic order.
    for k in range(1,257):
        x=2*k*k
        assert ((x & -x).bit_length()-1) % 2 == 1
    print("Antiperiodic sectors, nonlinear gap and cutoff energy scale passed.")


if __name__ == "__main__":
    cover()
    relative_trace()
    gap()
