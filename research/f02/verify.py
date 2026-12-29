"""Run with Sage's Python. Exact tensor checks and a rational tail enclosure."""
from math import gcd, isqrt
from fractions import Fraction as F
from sage.all import ZZ, matrix, identity_matrix
import sympy as S


def quartic():
    A, B, C, x, y = S.symbols('A B C x y', real=True)
    q = S.Matrix([A/y**2, B/y, C, -B*y, A*y**2])
    shear = S.Matrix(5, 5, lambda i, j:
                     S.binomial(i, j)*x**(i-j) if i >= j else 0)
    v = shear*q
    a, b, c, d, e = v
    assert S.expand(2*a*e-8*b*d+6*c*c-2*A*A-8*B*B-6*C*C) == 0
    assert S.simplify(v.jacobian([A,B,C,x,y]).det()*y*y
                      -4*A*(A+3*C)+8*B*B) == 0
    H = S.Matrix([[2,0,S.sqrt(3)],[0,-1,0],[S.sqrt(3),0,0]])
    assert H.eigenvals() == {3:1, -1:2}
    t = S.symbols('t', real=True)
    h = S.Rational(1,2)
    assert S.integrate(1-4*t**2,(t,0,h))+S.integrate(4*t**2-1,(t,h,1)) == 1
    assert S.integrate((1-t*t)**2/16,(t,-1,1)) == S.Rational(1,15)
    print('Quartic pairing, Jacobian, sphere and cusp integrals passed')


def reduced(limit):
    for a in range(1,isqrt(4*limit//3)+1):
        for b in range(-(a//2),a//2+1):
            for c in range(a,(limit+b*b)//a+1):
                if b < 0 and (a == c or 2*abs(b) == a):
                    continue
                if gcd(a,b,c) == 1:
                    yield a,b,c


def determinants():
    B = matrix(ZZ,[[0,1],[-1,0]])
    tested = [0,0]
    for a,b,c in reduced(60):
        M = matrix(ZZ,[[a,b],[b,c]])
        D = M.det()
        J = M*B
        T = J.tensor_product(J)
        Q = B.tensor_product(B)
        det = 12
        for m in (1,2):
            if m == 2:
                T = T.tensor_product(T)
                Q = Q.tensor_product(Q)
            K = (T-D**m*identity_matrix(ZZ,4**m)).right_kernel_matrix()
            assert K.nrows() == 4**m//2 and K.index_in_saturation() == 1
            G = K*Q*K.transpose()
            assert G.is_positive_definite()
            det *= (2*G).det()**6 if m == 1 else G.det()
        even = a%2 == c%2 == 0
        tested[even] += 1
        assert det == 3*2**(14 if even else 34)*D**12
    assert all(tested)
    print('Direct saturated kernels, ordinary and even cases:', tested)


def constant(X=1024):
    total = F()
    for a,b,c in reduced(X):
        D = a*c-b*b
        h = (2 if b == 0 else 3 if 2*b == a else 1) if a == c else 1
        j = 7 if a%2 == c%2 == 0 else 17
        total += F(6,h*2**j*D**6)
    # 8*2^(3/2)/(1-2^(-9/2)) < 24
    tail = F(6*24,128*X**4*isqrt(X))
    scale = 10**15
    print('K * 11! * sqrt(3) / pi^11 lies between',
          total*scale//1, 'and', (total+tail)*scale//1+1, 'in units of 1e-15')


if __name__ == '__main__':
    quartic()
    determinants()
    constant()
