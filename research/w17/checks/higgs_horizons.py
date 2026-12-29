"""Independent algebra checks for two inner ends and a gravitating tail."""
from sympy import (Matrix, Rational, atanh, diff, diag, eye, hessian, pi,
                   simplify, sqrt, symbols, zeros)

# Nontrivial mixing and electric displacement. Build the complement U directly.
X = Matrix([[1, 2, -1], [2, 1, 3], [-1, 3, 6]])/7
Y = Matrix([[9, 1, 2], [1, 6, -3], [2, -3, 8]])/5
assert Y.is_positive_definite
sig = zeros(3).row_join(-eye(3)).col_join(eye(3).row_join(zeros(3)))
U = eye(3)[:, 1:].row_join(zeros(3, 2)).col_join(X[:, 1:].row_join(Y[:, 1:]))
P = U*(U.T*sig*U).inv()*U.T*sig
assert P*P == P and P.T*sig == sig*P
p = Matrix(symbols("p:6"))
b = Matrix(symbols("b:3"))
d = Matrix(symbols("d:3"))
Z = P*p*b.T+(eye(6)-P)*p*d.T
assert (Z.T*sig*Z).applyfunc(simplify) == zeros(3)
assert ((Z[3:, :]-X*Z[:3, :]).T*Z[:3, :]-Z[3:, :].T*Z[:3, :]).is_symmetric()
# Parametrize tau by h/k = sinh(kv)/k, so C^2=1+h^2.
k,h,s,r,a,m,C,lam = symbols("k h s r a m C lam", positive=True)
U0 = atanh(h*s/sqrt(1+h*h))/k
Q0 = sqrt(1+h*h-h*h*s*s)
assert simplify(diff(Q0, s, 2)+k*k*diff(U0, s)**2*Q0) == 0
assert diff(Q0, s).subs(s, 0) == 0 and Q0.subs(s, 1) == 1
assert simplify(diff(Q0, s).subs(s, 1)+h*h) == 0
# Wronskian flux of two monopole expansions, at exterior and at a puncture.
f,g,F,G = symbols("f g F G", positive=True)
psi = f+F/r
q = g+G/r
J = 4*pi*r*r*(psi*diff(q, r)-q*diff(psi, r))
assert simplify(J-4*pi*(g*F-f*G)) == 0
# Throat equation for the limit at a fixed end.
psi = sqrt(C*C+2*m/r+a*a/r**2)
minus_lap = -diff(r*r*diff(psi, r), r)/r**2
assert simplify(r**4*psi**3*minus_lap-(m*m-a*a*C*C)) == 0
H = (2/r+4*diff(psi, r)/psi)/psi**2
assert simplify(H-2*(C*C-a*a/r**2)/(r*psi**4)) == 0
assert simplify(H.subs(r, a/C)) == 0
assert simplify(diff(H, r).subs(r, a/C)-C**2/(a*C+m)**2) == 0
x,y,z,z0 = symbols("x y z z0", real=True)
test = x*x+y*y-(z-z0)**2/4
assert hessian(test, (x,y,z)) == diag(2,2,-Rational(1,2))
assert sum(sorted(hessian(test, (x,y,z)).diagonal())[:2]) == Rational(3,2)
print("Two charged horizons: Poynting cancellation, tail, mass, barrier and throat passed.")
