"""Charge projection, velocity elimination, null limit and local radial barrier."""
from sympy import I, Matrix, Rational, eye, symbols, diag, simplify, sin, cos, diff, exp

def zero(m):
    assert m.applyfunc(simplify).is_zero_matrix

r, a, b, c, d = symbols("r a b c d", real=True)
j = Matrix([[0, -1], [1, 0]])
J = diag(j, j)
ell = Matrix([[a, b, c, d]])
A = ell.col_join(-ell*J)
zero(A*J-j*A)
zero(A*A.T-(ell*ell.T)[0]*eye(2))
S2 = eye(4)-A.T*A
zero(S2*J-J*S2)
zero(S2*J-(J-A.T*j*A))

# x+i y gives the transverse Poynting term -2r <Jx,y>.
X = Matrix(symbols("x:4", real=True))
Y = Matrix(symbols("y:4", real=True))
w = X+I*Y
P = eye(4)-I*r*J
assert simplify((w.H*P*w)[0]-(X.dot(X)+Y.dot(Y)-2*r*(J*X).dot(Y)))==0
zero(P*(eye(4)+I*r*J)-(1-r**2)*eye(4))
M = Matrix(2,4,symbols("m:8", real=True))
T = lambda t: M*(eye(4)+I*t*J)*M.T
zero(2*T(r)-(1+r)*T(1)-(1-r)*T(-1))

# A real rank-one derivative permits norm one. A pair of equal
# derivatives on a complex line fails near null motion above 1/sqrt(2).
m = Matrix([[1,0,0,0]])
assert (m*(eye(4)+I*J)*m.T)[0]==1
u = Rational(4,5)
m = u*eye(4)[:2,:]
assert (eye(2)-m*m.T).is_positive_definite
assert simplify((eye(2)-m*(eye(4)+I*Rational(9,10)*J)*m.T).det())<0
s, t, v = symbols("s t v", real=True)
assert simplify((v-r*t)**2+(1-r**2)*t*t-(v*v+t*t-2*r*t*v))==0
# A radial test and a unit-speed zero estimate.
R, z, U, f, V = symbols("R z U f V", real=True)
h = exp(U)*sin(R-z)
assert simplify(diff(h,U)**2+diff(h,z)**2-exp(2*U))==0
assert simplify(-exp(U)*(V-f**2)-exp(U)*f**2+exp(U)*V)==0
print("Two-component charge map, transverse Schur test, null failure and radial barrier passed.")
