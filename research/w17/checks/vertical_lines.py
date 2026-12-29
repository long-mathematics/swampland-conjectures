"""Relative Grassmannian, one nonreal line, and the two Kähler boundaries."""
from sympy import symbols, prod, diff, expand, Matrix, I, hessian, log, simplify

x,y,t,l,u,v,w,k,h,a,b=symbols("x y t l u v w k h a b")
P=prod(j*x+(4-j)*y+t for j in range(5))
p=expand((x-y)*diff(P,t).subs(t,0)).coeff(x,3).coeff(y,2)
assert p==320 and 2*p==640
assert (15+640-1)*174==113796
assert 2*(-2-4)==-12
F=v*w**3-u**4+t*v**4+(1+t**2)*(x*w**3+x*x*v*v)+x**3*w
subs={u:k*v,w:0,t:I}
assert simplify(F.subs(subs)-(I-k**4)*v**4)==0
cols=[f*diff(F,r).subs(subs) for r in (u,w) for f in (x,v)]
cols.append(diff(F,t).subs(subs))
D=Matrix(5,5,lambda i,j:expand(cols[j]).coeff(x,i).coeff(v,4-i))
assert simplify((D.det()/(32*I*k**6))**2)==1
Q=(l+h)*(l+4*h)
volume=expand(Q*(a*l+b*h)**3).coeff(l,1).coeff(h,4)
assert simplify(volume-b*b*(5*b+12*a))==0
assert expand(Q*l*(a*l+b*h)**2).coeff(l,1).coeff(h,4)==4*b*b
B=Matrix([[0,1],[12,5]])
assert (-hessian(log(volume),(a,b))-B.T*Matrix.diag(2/b**2,1/(5*b+12*a)**2)*B).applyfunc(simplify).is_zero_matrix
print("640 lines, nonreal incidence, pencil axis and classical Kähler limits passed.")
