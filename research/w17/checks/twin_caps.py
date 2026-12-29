"""Constraint and flux identities for a capped pair of half-turn strands."""
import sympy as s

x,u,v=s.symbols("x u v",real=True)
b=s.symbols("b",positive=True)
p=s.Function("p")(x,u)
xyz=[x,u,v]
g=s.diag(1,b*b/p,b*b*p)
gi=g.inv()
def Gamma(i,j,k):
    return s.simplify(sum(gi[i,m]*(s.diff(g[m,k],xyz[j])+s.diff(g[m,j],xyz[k])
                                  -s.diff(g[j,k],xyz[m]))/2 for m in range(3)))
G=[[[Gamma(i,j,k) for k in range(3)] for j in range(3)] for i in range(3)]
ric=0
for i in range(3):
    for j in range(3):
        ri=s.diff(G[j][i][i],xyz[j])-s.diff(G[j][i][j],xyz[i])
        ri+=sum(G[j][m][j]*G[m][i][i]-G[j][m][i]*G[m][i][j] for m in range(3))
        ric+=gi[i,i]*ri
curv=-s.diff(p,u,2)/(2*b*b)
B2=s.diff(p,x)**2/(2*p**2)
assert s.simplify(ric-2*curv+B2)==0
K,F2,h,d,A,k=s.symbols("K F2 h d A k")
vals=[A,h,h,k/2-h+d,k/2-h-d]
assert sum(vals)==A+k
ham=2*K-B2+sum(vals)**2-sum(z*z for z in vals)-F2/2
d2=K-B2/2+k*A+k**2/2-h**2-(k/2-h)**2-F2/4
assert s.simplify(ham-2*(d2-d*d))==0
assert s.simplify(d2.subs({A:0,h:0,F2:0,K:0,p:1}).doit()-k*k/4)==0
for i in range(3):
    div=sum(G[j][i][j]*(vals[i]-vals[j]) for j in range(3))
    assert s.simplify(div)==0
print("Direct Ricci and diagonal constraint calculation passed.")

M=s.symbols("M",positive=True)
r=s.Function("r")(x)
U=s.Function("U")(x)
D=lambda a:s.diff(a,x)
W=D(U)/D(r)
extR=2*(1-D(r)**2-2*r*D(D(r)))/r**2
ec=extR+4*W*U/r+2*(U/r)**2
assert s.simplify(ec-2*D(r*(1-D(r)**2+U**2))/(D(r)*r**2))==0
assert s.simplify(D(U/r)-(W-U/r)*D(r)/r)==0
mass=b*(1+k*k*b*b/4)/2
a0=-(1/b**2+k*k/4)/k
assert s.simplify((d2.subs({K:1/b**2,h:k/2,A:a0,p:1,F2:0})).doit())==0
assert s.simplify(a0+mass/(b*b*(k*b/2)))==0
print("Constant cylinder and variable-radius vacuum joins passed.")

a,t=s.symbols("a t",positive=True)
w=s.sqrt(a*a+x*x)
T=u/w
ratio=s.diff(T,x)**2+s.diff(T,u)**2
assert s.simplify(ratio.subs(u,t*w)-(1+t*t*x*x/w**2)/w**2)==0
# For a sample smooth polynomial transition in the interior of the interval,
# check flux and strict capacity excess at large radius.
z=4*t-1
f=z**3*(10-15*z+6*z**2)
I=(t,s.Rational(1,4),s.Rational(1,2))
assert s.integrate(s.diff(f,t),I)==1
co=s.integrate((1+t*t)*s.diff(f,t)**2,I)
assert co*(s.atan(s.Rational(1,2))-s.atan(s.Rational(1,4)))>1
print("Cap flux and logarithmic coefficient checked.",co)
