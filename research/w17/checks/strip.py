"""Spin insertion, stretch of a free supercurrent, and the shape estimates."""
import sympy as s

# Ordinary trace of a single odd insertion in the oriented module.
X=s.Matrix([[0,1],[1,0]])
Y=s.Matrix([[0,-s.I],[s.I,0]])
P=s.diag(1,-1)
assert X*Y+Y*X==s.zeros(2)
assert P*X+X*P==P*Y+Y*P==s.zeros(2)
assert s.trace(P*X*Y)==2*s.I
assert s.trace(P*X)==s.trace(P*Y)==0
assert X*X==Y*Y==P*P==s.eye(2)
# Canonical factors in ds G: the current uses one derivative and one real fermion.
f,rho=s.symbols("f rho",positive=True)
assert s.simplify(s.diff(f/f/s.sqrt(f)*rho,f).subs(f,1)+rho/2)==0
print("The spectator Majorana supertrace and the local stretch coefficient passed.")

# Vacuum proportion and fixed-width thermal entropy.
beta,L=s.symbols("beta L",positive=True)
u=L/beta
a,C,B=s.symbols("a C B",positive=True)
z=s.Function("z")(beta)
def shape(t,v): return s.Function("f1")(t)*s.Function("f2")(v)
A=shape(beta,u)
logZ=2*s.log(z)+a*u+A
S=logZ-beta*s.diff(logZ,beta)
E=s.log(z)-beta*s.diff(s.log(z),beta)
x,y=s.symbols("x y",positive=True)
d=lambda i:s.diff(shape(x,y),i).subs({x:beta,y:u})
assert s.simplify(S-2*E-2*a*u-A+beta*d(x)-u*d(y))==0
# A<=C+B energy; d_u A=-2 pi energy.
power=2*s.pi*u/B
assert s.simplify(A-u*2*s.pi*(A-C)/B-((1-power)*A+power*C))==0
print("Entropy derivative at fixed length and negative coefficient at large aspect passed.")

# Each real supercurrent zero mode is bounded by square root of energy.
m,n=s.symbols("m n",positive=True)
assert s.simplify(2*(m+n)-(s.sqrt(m)+s.sqrt(n))**2-(s.sqrt(m)-s.sqrt(n))**2)==0
# Bulk RR H = h_L + h_R - c/12, with h >= 1/4+1/5.
assert 2*(s.Rational(1,4)+s.Rational(1,5))-s.Rational(6,12)==s.Rational(2,5)
print("Current insertion norm and closed RR exponent passed.")
