"""Optional independent symbolic checks. Requires SymPy. Run without -O."""
import sympy as S
if not __debug__:
    raise RuntimeError("run without -O")
u,b,x,s=S.symbols("u b x s")
def zero(g):
    assert S.cancel(g)==0

ell=b
f=b**6+2*b**5+31*b**4-4*b**3+31*b**2+2*b+1
zero(f-b**3*(s**3+2*s**2+28*s-8).subs(s,b+1/b))
mu=lambda z:-(3*z+1)/(z+3)
L=b**2
M=mu(b)
k=-(3+L)/(1+3*L)
zero(mu(k)-1/L)
zero(k*k-M/L-(b+1)*f/(b**2*(b+3)*(1+3*b*b)**2))
A=u**2+3*(b+1)*u+b
B=(u-1)**3*(u-b*b)
F=x**3+2*A*x*x+B*x
zero(A*A-B-u*((b+3)*u+3*b+1)**2)
zero(16*S.discriminant(F,x)-64*B*B*(A*A-B))
h=1/(4*u)+1/(2*(u-M))
r=(u+b*M)/(4*u*(u-1)*(u-b*b)*(u-M))
zero(4*(A*A-B)*h-(2*A*A.diff(u)-B.diff(u)))
zero(4*B*(A*A-B)*r-(A*B.diff(u)-2*B*A.diff(u)))
for j,(row,primitive) in enumerate([
   (-h+r*x, (-2*h-4*A*r)*x-2*r*x**2),
   (-B*r+h*x, 2*B*r*x-2*h*x**2)]):
    zero(-x**j*F.diff(u)-2*F*row-2*F*primitive.diff(x)+primitive*F.diff(x))
print("Matching, discriminant and Gauss-Manin identities passed.")
from verify_g21 import A,C,alpha,beta
J=S.Matrix([[0,1],[-1,0]])
Q=S.kronecker_product(J,J)
def arms(w):
    labels=[]
    for a,c,row in zip(A,C,w):
        T=S.kronecker_product(S.Matrix(2,2,a),S.Matrix(2,2,c))
        assert T.T*Q*T==Q
        labels.extend([S.Matrix(row),-T*S.Matrix(row)])
    P=S.Matrix.hstack(*labels)
    assert P*S.ones(8,1)==S.zeros(4,1)
    return P
Z=arms(alpha).T*Q*arms(beta)
assert sum(Z[i,j] for i in range(8) for j in range(i+1,8))==-8
assert sum(Z[i,i] for i in (0,2,4,6))==6
assert sum(Z[i,i] for i in (1,3,5,7))==6
print("Closure and ordered intersection contributions -8, +6 passed.")
