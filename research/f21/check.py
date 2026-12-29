"""Symbolic and exact tests for the Legendre arc and block formulas.

Run with Python 3 and SymPy. No numerical period matching is used.
"""

from itertools import product
from sympy import (I, Matrix, Rational, diag, diff, eye, factor, kronecker_product,
                   simplify, symbols, MatrixBase)


def zero(expr):
    if isinstance(expr, MatrixBase):
        assert all(factor(x) == 0 for x in expr), expr
    else:
        assert factor(expr) == 0, expr


def picard_fuchs():
    u, z = symbols("u z")
    P = u*(u-1)*(u-z)
    # Every displayed differential is divided by du/y.
    gu = u*(u-1)/(2*(u-z))
    lhs = z*(1-z)*3/(4*(u-z)**2)+(1-2*z)/(2*(u-z))-Rational(1, 4)
    zero(lhs - (diff(gu, u) - gu*diff(P, u)/(2*P)))
    a = (1-2*z)/(z*(1-z))
    b = -1/(4*z*(1-z))
    W = 1/(z*(1-z))
    zero(diff(W,z)+a*W)
    zero(2*b-diff(a,z)-a**2/2 - (1-z+z*z)/(2*z*z*(1-z)**2))
    # Verify composition with a completely free third jet by chain rule.
    y1,y2,y3,t1,t2,t3 = symbols("y1 y2 y3 t1 t2 t3")
    def schwarz(f,g,h):
        return h/f-Rational(3,2)*(g/f)**2
    H = schwarz(y1*t1,y2*t1**2+y1*t2,y3*t1**3+3*y2*t1*t2+y1*t3)
    zero(H-schwarz(y1,y2,y3)*t1**2-schwarz(t1,t2,t3))
    print("Relative exact form, Wronskian, Schwarzian and composition verified")


def weil(z):
    R = Matrix([[1,1],[z,z.conjugate()]])
    return (R*diag(I,-I)*R.inv()).applyfunc(simplify)


def mob(B, z):
    w = B*Matrix([1,z])
    return simplify(w[1]/w[0])


def orientations():
    matrices = [Matrix([[a,b],[c,d]]) for a,b,c,d in product(range(-1,2), repeat=4)
                if a*d != b*c]
    z = Rational(1,3)+Rational(4,3)*I
    J = weil(z)
    zero(J*J+eye(2))
    for B in matrices:
        positive = B.det() > 0
        w = mob(B, z if positive else z.conjugate())
        assert w.as_real_imag()[1] > 0
        zero(weil(w)*B-(1 if positive else -1)*B*J)
    # A reflection with nonsquare discriminant and its axis.
    B = Matrix([[1,1],[1,-1]])
    u = I*2**Rational(1,2)-1
    zero(mob(B,u.conjugate()) - u)
    zero(B*weil(u)+weil(u)*B)
    print(len(matrices), "orientation cases and an irrational-endpoint axis verified")


def block():
    # Use the conjugate flat bases with opposite orientations.
    P = Matrix([[1+I,2-I],[3*I,1]])
    Pc = P.conjugate()
    C = Pc.inv()*P
    H = Matrix([[1,3],[0,1]])
    zero((H*Pc).inv()*(H*P)-C)
    B = Matrix([[2,1],[1,-3]])
    r, rp, wp = symbols("r rp wp", nonzero=True)
    R = Matrix([[r,rp/wp],[0,r/wp]])
    Pw = B*Pc*R
    zero(wp*Pw.det()/(B.det()*Pc.det()) - r**2)
    zero(Pw.inv()*B*P - R.inv()*C)
    for A in (P, B, R):
        skew = Matrix([[0,1],[-1,0]])
        zero(A*skew*A.T - A.det()*skew)
    print("Single-valued comparison and block reconstruction verified")


def tensors():
    # Choose oriented bases on both sides for the cup product.
    J = weil(1+2*I)
    K = weil(-1+2*I)
    T = diag(1,-1)
    zero(K*T+T*J)
    B = Matrix([[0,1],[-1,0]])
    # Rows of the Hom matrix correspond to target coefficients.
    M = T*B.inv()
    u = Matrix([M[j,i] for i in range(2) for j in range(2)])
    zero(kronecker_product(J,K)*u + u)
    Q = kronecker_product(B,B)
    assert (u.T*Q*u)[0] == -2
    v = kronecker_product(u,u)
    zero(kronecker_product(J,K,J,K)*v-v)
    assert (v.T*kronecker_product(Q,Q)*v)[0] == 4
    # On the Lie algebra the stabilizer of an anti-pair is the graph.
    h, e, f = diag(1,-1), Matrix([[0,1],[0,0]]), Matrix([[0,0],[1,0]])
    Xs = (h,e,f)
    rows = Matrix.hstack(*([kronecker_product(A,eye(2))*u for A in Xs]
                           + [kronecker_product(eye(2),A)*u for A in Xs]))
    assert rows.rank() == 3
    for A in Xs:
        zero((kronecker_product(A,eye(2))+kronecker_product(eye(2),T*A*T.inv()))*u)
    print("Anti-pair, primitive block sign, square four and graph Lie algebra verified")


if __name__ == "__main__":
    picard_fuchs()
    orientations()
    block()
    tensors()
