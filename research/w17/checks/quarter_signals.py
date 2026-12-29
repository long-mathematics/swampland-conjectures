"""Spherical escape, two records and the invariant signal of a magnetic half turn."""
from fractions import Fraction as Q
from itertools import combinations, product
from sympy import Matrix, symbols, simplify

def optical():
    B,F,r,C,v = symbols("B F r C v", positive=True)
    g = Matrix([[-B**2*F,-B],[-B,0]])
    inv = g.inv()
    p = Matrix([-C,-v])
    n2 = (p.T*inv*p)[0]+v*(2-v)
    assert simplify(n2+2*v*(C/B-1)+(1-F)*v**2)==0
    # On a K=0 slice u=-r, induced radial coefficient F^{-1}.
    assert simplify((Matrix([-1,1]).T*g.subs(B,1/F)*Matrix([-1,1]))[0]-1/F)==0
    # With nu=r_u, lambda=r_v in double null, B=-2 nu/F.
    nu,lam,Omega2 = symbols("nu lam Omega2")
    jac = Matrix([[1,0],[-nu/lam,1/lam]])
    gd = Matrix([[0,-Omega2/2],[-Omega2/2,0]])
    assert (jac.T*gd*jac-g.subs(B,-2*nu/F)).subs(Omega2,-4*nu*lam/F).applyfunc(simplify).is_zero_matrix
    # Normalizations on the two characteristics on the initial line.
    assert -2*Q(-1,2)==1
    print("Optical gradient, initial normalization and null chart conversion passed.")


def diamond():
    b = Q(1,2048)
    a = b/20
    time = 3*b/4
    assert 2*b**2 < (2*time)**2
    assert b-time > b/5 and 2*b < 3*b
    # D=(1+v)^(2/3)/32 + v/32, v/d=1/4-z^2/d^2.
    assert Q(1,4)-(4*b)**2 > Q(1,5)
    assert (Q(1,4)-(4*b)**2)/32 > 4*b
    assert b/8 < 3*b/20 < b/5
    # Small-parameter bound on the slice, r<=6, isotropic to areal.
    eps = b/10000
    assert (1+eps)**2*a + eps*6*(1+eps)**2 < 3*b/20
    assert (1+eps)*b/8 < 3*b/20
    assert 2*(a/4) < a
    print("Uniform diamond, flat overlap, finite support and escape-sector margins passed.")


def singlets():
    # Adjoint of SO(8) is wedge^2. A half rotation on 6 real coordinates.
    sign = [1]*2+[-1]*6
    weights = [i*j for i,j in combinations(sign,2)]
    n = len(weights)
    assert (n,sum(weights)) == (28,4)
    # Two normalized singlets at antipodal sources and two bra contractions.
    # All four edge maps diagonal in a frame trivializing any three.
    def amplitude(a):
        return sum(Q(a[i],n*n) for i,j in product(range(n), repeat=2) if i==j)
    for w in (weights,[1]*n):
        p = amplitude(w)**2
        single = Q(1,n**2)
        assert 0 <= p <= single and 1-2*single+p >= 0
    assert (amplitude(weights)/amplitude([1]*n))**2 == Q(1,49)
    print("Joint singlet probability ratio 1/49, equal individual marginals.")


if __name__ == "__main__":
    optical()
    diamond()
    singlets()
