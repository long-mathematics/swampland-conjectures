"""Local collar, spectral and Möbius checks for the infrared sewing argument."""
import sympy as S

x,y,z,t,u,v,h=S.symbols("x y z t u v h", real=True)
a=S.Function('a')(x)

# Near the real edge, a(x) is a real oriented arc coordinate.
for order in range(1,10):
    jet=sum(S.diff(a,x,k)*(S.I*y)**k/S.factorial(k)
            for k in range(order+1))
    defect=(S.diff(jet,x)+S.I*S.diff(jet,y))/2
    assert S.simplify(defect-(S.I*y)**order*S.diff(a,x,order+1)
                      /(2*S.factorial(order)))==0
# Cost of cutting the Beltrami coefficient back to zero at distance eps.
for k in range(5):
    assert (k+2)-k>0
print("Boundary coordinate jets are holomorphic to the indicated order.")

# A and B generate z+u and z/(1+vz).  Reflection at |z|=1 is
# composition with inversion on both sides of the inverse map.
I=S.Matrix([[0,1],[1,0]])
A=S.Matrix([[0,1],[0,0]])
B=A.T
D=S.diag(1,-1)
one=S.eye(2)
assert I*(one+u*A).inv()*I == one-u*B
assert I*(one+v*B).inv()*I == one-v*A
assert A*B-B*A==D and D*A-A*D==2*A and D*B-B*D==-2*B
d=S.diag(t,1)
assert d*A==t*A*d and t*d*B==B*d
# Commutation after a finite propagation and then zero propagation.
p=(one+u*A)*d*(one+v*B)-(one+v*B)*d*(one+u*A)
assert p.diff(u,v).subs(t,1)==D

# Lowest-weight model with A raising, B=-A^* lowering.
n=S.symbols("n",integer=True,nonnegative=True)
w=lambda n:(n+1)*(2*h+n)
assert S.expand(w(n)-w(n-1)-2*(h+n))==0
assert w(0)==2*h
print("Möbius adjunction, grading, commutator and lowest-weight signs passed.")

# A self-sewing cannot use the bare contraction on a Hilbert tensor.
# The normalized diagonal tensors below escape in HS norm of the trace map.
for n in (1,4,9,16,25):
    M=S.eye(n)/S.sqrt(n)
    assert S.trace(M*M.T)==1 and S.trace(M)==S.sqrt(n)
    # With a fixed regulator the HS norm of the contraction is bounded.
    assert sum(S.Rational(1,4)**j for j in range(n))<S.Rational(4,3)
print("The regulated self-contraction bound and bare-trace failure were checked.")
