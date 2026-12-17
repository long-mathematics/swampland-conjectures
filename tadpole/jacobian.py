"""Independent polynomial construction from the defining equations, modulo 1021."""
from sextic import D,full,budget,deg,exact,opp
from sympy import symbols, Matrix, Poly, primitive_root, nthroot_mod
p=1021
r=int(nthroot_mod(2,3,p))
u=pow(int(primitive_root(p)),(p-1)//12,p)
assert r**3%p==2 and pow(u,6,p)==p-1 and pow(u,4,p)!=1
X=symbols("x0:6")
def jac(label):
 typ,a,h=D[abs(label)]
 y=[X[j] for j in a]
 rows=[]
 sign=1 if label>0 else -1
 if typ=='C':
  for j,s in enumerate(h):
   x=y[2*j]
   z=pow(u,1+2*s,p)*y[2*j+1]
   rows.extend([x-z,sum(x**(5-k)*z**k for k in range(6))])
 else:
  sign*= -(-1)**sum(a[j]>a[k] for j in range(6) for k in range(j+1,6))
  for j in range(2):
   y[3*j+2]*=pow(u,2*h[j],p)
   x,b,c=y[3*j:3*j+3]
   rows.extend([x*x-r*b*c,x**4+r*b*c*x*x+r*r*b*b*c*c])
  L=y[1]**3+y[2]**3
  R=pow(u,3,p)*(y[4]**3+y[5]**3)
  rows.extend([L+R,L-R])
 assert Poly(sum(rows[j]*rows[j+1] for j in (0,2,4))-sum(x**6 for x in X),*X,modulus=p).is_zero
 J=Matrix(rows).jacobian(X)
 # Direct Leibniz expansion on the sparse matrix.
 def determinant(row,left):
  if not left:return 1
  return sum((-1)**i*J[row,k]*determinant(row+1,left[:i]+left[i+1:]) for i,k in enumerate(left) if J[row,k]!=0)
 return {a:sign*int(v)*pow(216,-1,p)%p for a,v in Poly(determinant(0,list(range(6))),*X,modulus=p).terms() if max(a)<=4}
for vec in [full,budget,deg]:
 data={}
 for label in vec:
  for a,x in jac(label).items():data[a]=(data.get(a,0)+x)%p
 Q,Z=exact(vec)
 calc={opp(a):sum(x*r**(i//4)*u**(i%4) for i,x in enumerate(v))%p for a,v in Z.items()}
 assert all(data.get(a,0)==calc.get(a,0) for a in set(data)|set(calc))
 print('defining equations and Jacobians agree mod',p,'for Q =',Q)
